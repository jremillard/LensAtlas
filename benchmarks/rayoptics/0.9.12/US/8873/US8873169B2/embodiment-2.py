"""Zoom lens, 10 elements, 5.13 to 49 mm, f/3.46 to 6.08. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d7, d14, d16, d19
    1: (1.48266, 0.98, 17.25, 1.0, 1.0, 5.95),
    2: (3.07843, 9.4, 6.4, 3.89, 3.23, 6.78),
    3: (8.05921, 21.09, 1.01, 5.6, 11.25, 2.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-731.962, -1.14926e-05, 2.33213e-07, -2.00137e-09, 7.71487e-12),
    4: (99.8388, -2.44978e-05, -9.36072e-06, 4.56818e-07, -5.66208e-09),
    5: (-0.729895, 2.81012e-05, -1.52919e-05, 2.94629e-07, 1.40575e-08),
    8: (-1.45251, 0.0011032, 7.89281e-05, 4.45072e-06, 1.51504e-06),
    9: (15.4426, 0.00154338, 0.000103118, 1.01919e-06, 2.61339e-06),
    17: (0.0336016, -2.80855e-05, 5.01565e-06, -2.92177e-07, 5.9186e-09),
}  # fmt: skip


def rows(d3, d7, d14, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (19.196, 0.8, 1.95906),  # 1
        (16.67, 3.8, 1.497),
        (-153.334, d3, None),
        (-86.714, 0.7, 2.0),
        (5.055, 2.5, None),  # 5
        (10.374, 1.2, 1.95906),
        (24.936, d7, None),
        (6.76, 1.3, 1.58313),
        (-28.022, 0.92, None),
        (0.0, 1.48, None),  # 10
        (12.833, 0.5, 1.92286),
        (6.622, 0.59, None),
        (-15.354, 1.3, 1.60311),
        (-6.671, d14, None),
        (-17.789, 0.5, 1.48749),  # 15
        (35.611, d16, None),
        (10.299, 2.0, 1.6968),
        (-343.76, 0.6, 1.95906),
        (43.475, d19, None),
        (0.0, 0.8, 1.51633),  # 20
        (0.0, 0.9, None),  # 21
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
lens = build(table, epd=epd, angle=37.25)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
