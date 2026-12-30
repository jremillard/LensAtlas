"""Miniature camera lens, 5 elements, 3.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.163, 0.10874, 0.062222, -0.31218, 0.89495, -1.4347, 1.2065, -0.43873),
    2: (-12.8304, -0.16459, 0.11335, 0.41794, -1.4499, 2.0154, -1.4536, 0.41486),
    3: (0.0, -0.2071, 0.30988, 0.42942, -1.8791, 2.6865, -1.7534, 0.42392),
    4: (-8.6089, -0.01285, 0.25623, 0.24002, -1.3206, 2.7926, -3.0426, 1.7847),
    5: (-23.1775, -0.23993, -0.32976, 2.2161, -8.3135, 16.819, -17.954, 8.0656),
    6: (-15.71, -0.23353, 0.029224, -0.085734, 0.089295, -0.020911, -0.055478, 0.067305),
    7: (-26.3, -0.057017, 0.036496, -0.10962, 0.082574, -0.050085, 0.022042, -0.0037216),
    8: (-0.7381, 0.090372, -0.010201, 0.0046944, -0.035802, 0.028824, -0.0085775, 0.00089736),
    9: (-6.2951, -0.097099, 0.067284, -0.021344, 0.0044035, -0.00060643, 5.0043e-05, -1.8489e-06),
    10: (-26.3, -0.058821, 0.021739, -0.0062347, 0.00093836, -7.7001e-05, 5.3669e-06, -2.8902e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3334, 0.6176, 1.55),  # 1
    (5.3984, 0.0648, None),
    (7.8006, 0.232, 1.67),
    (3.2403, 0.4175, None),
    (-8.8282, 0.3216, 1.55),  # 5
    (-14.171, 0.4507, None),
    (75.5814, 0.5175, 1.55),
    (-1.6117, 0.4567, None),
    (-1.7705, 0.363, 1.55),
    (4.2104, 0.2055, None),  # 10
    (0.0, 0.3, 1.52),
    (0.0, 0.423, None),  # 12
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
