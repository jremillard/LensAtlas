"""Zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.64 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d6, d20
    1: (2.82967, 23.8068, 14.7252),
    2: (4.09389, 7.9033, 24.0734),
    3: (4.97436, 1.0085, 35.5235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.387, 1.9235e-05, 1.45e-07, 1.3915e-09, 1.597e-12),
    14: (-0.8636, -3.4025e-05, 1.6024e-06, -2.10621e-07, 7.1555e-09),
    20: (-9.509, 0.0002456, 2.77e-06, -3.17e-08, 4.6515e-10),
}  # fmt: skip


def rows(d6, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (25.1496, 1.8, 1.77377),  # 1
        (8.2125, 5.45, None),
        (196.3246, 0.8, 1.755),
        (27.6871, 1.3, None),
        (16.4584, 2.4, 1.84666),  # 5
        (32.8415, d6, None),
        (48.1525, 0.8, 1.8081),
        (29.9255, 1.9, 1.6516),
        (-48.2103, 3.5766, None),
        (9.6852, 1.95, 1.603),  # 10
        (25.9987, 1.0, None),
        (0.0, 1.3, None),
        (-2813.1247, 0.8, 1.8208),
        (16.7458, 0.6, None),
        (0.0, 1.15, None),  # 15
        (20.3251, 1.75, 1.497),
        (-90.6835, 0.8, 1.834),
        (17.5678, 0.45, None),
        (12.4017, 2.15, 1.6691),
        (-71.9576, d20, None),  # 20
        (0.0, 1.0, 1.5168),
        (0.0, 2.13, None),
        (0.0, 1.87, 1.5168),
        (0.0, 0.3, None),
        (0.0, 0.7, 1.5168),  # 25
        (0.0, 0.5, None),  # 26
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
lens = build(table, epd=epd, angle=39.495)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
