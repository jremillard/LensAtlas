"""Miniature camera lens, 6 elements, 4.504 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.87667

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-4.0, 0.10545, -0.0016077, -0.01087, 0.026222, -0.027061, 0.013886, -0.0027271, 0.0, 0.0),
    3: (0.0, 0.18185, -0.047887, 0.0417, 0.010073, -0.047235, 0.037938, -0.0095484, 0.0, 0.0),
    5: (0.0, 0.0076184, -0.016817, 0.017843, -0.0032778, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -0.15857, 0.075924, -0.06975, 0.050071, -0.011421, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.13664, -0.053238, 0.042107, -0.06123, 0.083993, -0.038087, 0.0, 0.0, 0.0),
    8: (0.0, -0.10966, -0.14476, 0.27497, -0.26618, 0.14355, -0.035095, 0.0, 0.0, 0.0),
    9: (0.0, 0.15887, -0.30141, 0.71828, -0.91288, 0.60659, -0.19188, 0.024831, 0.0, 0.0),
    10: (0.0, -0.12491, -0.30036, 0.91057, -1.1162, 0.70845, -0.23023, 0.031604, 0.0, 0.0),
    11: (0.0, -0.21304, -0.079219, -0.061576, 0.62302, -0.74689, 0.36323, -0.065247, 0.0, 0.0),
    12: (0.0, 0.067336, 0.017158, -0.42727, 0.86789, -0.70771, 0.26893, -0.039633, 0.0, 0.0),
    13: (0.0, -0.017651, -0.066455, 0.075902, -0.04804, 0.020718, -0.0059994, 0.0010864, -0.00010913, 4.6016e-06),
    14: (0.0, -0.0090431, -0.062632, 0.056511, -0.029123, 0.0096791, -0.0020887, 0.00028183, -2.1634e-05, 7.2377e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8, None),  # 1
    (-3.326, 0.25, 1.5439),
    (-2.626, 0.55, None),
    (0.0, -0.248, None),  # 4: stop
    (1.873, 0.424, 1.5352),  # 5
    (2.629, 0.327, None),
    (6.774, 0.465, 1.5439),
    (-3.991, 0.194, None),
    (-1.302, 0.431, 1.6713),
    (-7.191, 0.035, None),  # 10
    (5.088, 0.3, 1.615),
    (-2.921, 1.911, None),
    (-3.959, 0.3, 1.5439),
    (8.596, 0.051, None),
    (0.0, 0.11, 1.5168),  # 15
    (0.0, 0.69, None),  # 16
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=35.16)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
