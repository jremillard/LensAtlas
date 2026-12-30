"""Zoom lens, 10 elements, 4.13 to 56.21 mm, f/2.88 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d14, d16, d18
    1: (1.43403, 0.71, 25.85, 2.86, 5.61, 2.38),
    2: (1.88704, 1.37, 16.58, 3.24, 4.46, 4.66),
    3: (4.76271, 15.59, 3.07, 4.84, 5.79, 12.1),
    4: (9.36833, 30.92, 2.74, 6.03, 22.2, 2.27),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.129368, -1.88809e-05, 4.74092e-07, 0.0),
    11: (-0.212053, -0.000133629, 2.87874e-07, -1.88648e-08),
    14: (-1.10715, 4.87229e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (35.277, 1.0, 1.94595),  # 1
        (23.727, 2.8, 1.883),
        (133.434, d3, None),
        (62.92, 0.6, 1.85135),
        (7.437, 4.11, None),  # 5
        (-21.883, 0.6, 1.5168),
        (13.179, 0.3, None),
        (11.709, 1.93, 1.94595),
        (26.079, d9, None),
        (0.0, 0.5, None),  # 10
        (9.984, 2.1, 1.59201),
        (11.375, 0.8, 1.94595),
        (7.727, 3.57, 1.65844),
        (-19.364, d14, None),
        (9.476, 1.4, 1.92286),  # 15
        (6.882, d16, None),
        (11.108, 2.56, 1.48749),
        (-589.321, d18, None),
        (0.0, 0.8, 1.5168),
        (0.0, 1.0, None),  # 20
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
lens = build(table, epd=epd, angle=36.24)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
