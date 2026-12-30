"""Miniature camera lens, 7 elements, 3.799 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.65174

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-101.7, -0.080761, 0.010969, 0.033329, -0.0020808, -0.087745, 0.10241, -0.036453),
    3: (-403.82, -0.082896, 0.012503, 0.10379, -0.18227, 0.051498, 0.12458, -0.089356),
    4: (-12.093, 0.015449, -0.034001, -0.012922, -0.037227, -0.093281, 0.15374, -0.10036),
    5: (-94.073, -0.052361, -0.074462, 0.10567, -0.18346, 0.0018178, 0.14968, -0.085746),
    6: (0.0, -0.046775, -0.040444, 0.059867, -0.062544, 0.002573, 0.075219, -0.03579),
    7: (0.0, -0.06459, -0.048055, 0.071691, -0.034812, -0.03792, 0.061909, -0.017354),
    8: (-257.61, -0.11817, -0.022007, -0.027516, 0.028873, 0.021302, -0.026014, 0.0050441),
    9: (4.9779, -0.10097, -0.00053593, 0.0017765, 0.00035064, 0.0017285, -0.0011267, -2.9285e-05),
    10: (0.21504, 0.012895, 0.023291, -0.0090269, -0.0003248, 0.0008646, 1.2573e-05, -8.1684e-05),
    11: (-3.963, -0.059953, 0.03207, -0.00075922, -0.00039659, -8.3044e-05, -2.0694e-05, 8.4288e-06),
    12: (313.94, -0.016834, -0.0017479, -0.00024308, -0.0001653, 4.8859e-05, 1.4724e-05, 1.5996e-06),
    13: (-22.939, -0.0046804, -0.00027709, -6.2288e-05, 1.0414e-05, 1.9847e-06, 2.4064e-07, -4.493e-08),
    14: (-7.7775, -0.0023228, -0.00030217, 8.6052e-05, 1.0386e-05, 3.5893e-07, -8.0651e-08, -5.2851e-09),
    15: (-8.0812, -0.022947, 0.003319, -0.00033459, 8.0898e-06, 2.1734e-06, 2.8656e-07, -3.5136e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.04, None),  # 1: stop
    (40.079, 0.2, 1.651),
    (14.995, 0.366, None),
    (2.947, 0.451, 1.5445),
    (-7.061, 0.03, None),  # 5
    (2.703, 0.2, 1.7174),
    (2.482, 0.722, None),
    (11.146, 0.423, 1.6713),
    (3.651, 0.306, None),
    (-5.192, 0.704, 1.8042),  # 10
    (-1.082, 0.02, None),
    (-33.368, 0.2, 1.5388),
    (3.167, 0.344, None),
    (11.522, 0.2, 1.5388),
    (1.159, 0.632, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.5, None),  # 17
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
lens = build(ROWS, angle=38.25)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
