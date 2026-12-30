"""Zoom lens, 14 elements, 3.82 to 149.39 mm, f/1.65 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d7, d14, d15, d17, d22, d24
    1: (2.31515, 0.52, 31.66, 5.56, 2.12, 1.98, 3.05),
    2: (12.9267, 25.61, 6.57, 1.98, 0.85, 7.29, 2.59),
    3: (30.2409, 31.12, 1.06, 0.67, 2.43, 1.87, 7.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.790957, -2.44765e-05, 1.56884e-07, -2.31065e-09, -3.06071e-12),
    17: (0.0, 0.000115112, -4.15838e-07, -8.6058e-11, 0.0),
    21: (-0.234811, -4.61556e-05, -2.127e-06, -1.92241e-08, 4.61138e-10),
    22: (0.0, -2.58984e-06, -1.88828e-06, 1.51967e-09, 0.0),
}  # fmt: skip


def rows(d7, d14, d15, d17, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (64.609, 1.4, 1.85478),  # 1
        (38.459, 5.06, 1.497),
        (290.666, 0.15, None),
        (40.05, 3.04, 1.59522),
        (157.406, 0.1, None),  # 5
        (32.512, 2.52, 1.59522),
        (68.128, d7, None),
        (62.804, 0.65, 2.001),
        (7.075, 4.71, None),
        (-22.167, 1.94, 1.95906),  # 10
        (-9.528, 0.45, 1.883),
        (32.706, 0.12, None),
        (16.243, 1.22, 1.92286),
        (40.881, d14, None),
        (0.0, d15, None),  # 15
        (10.955, 5.37, 1.55332),
        (-21.087, d17, None),
        (9.788, 2.13, 1.48749),
        (29.249, 0.5, 2.001),
        (7.21, 2.46, None),  # 20
        (8.973, 3.53, 1.55332),
        (-17.677, d22, None),
        (-128.328, 0.4, 1.883),
        (6.353, d24, None),
        (12.655, 2.59, 1.66672),  # 25
        (-14.832, 2.38, None),
        (0.0, 2.0, 1.51633),
        (0.0, 0.5, None),  # 28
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
lens = build(table, epd=epd, angle=41.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
