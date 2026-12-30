"""Miniature camera lens, 6 elements, 5.53 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.071, 0.00021738, -0.0078132, 0.028667, -0.057231, 0.06731, -0.048278, 0.020587, -0.0047944, 0.00046252),
    3: (-95.5052, -0.023712, 0.01137, 0.056272, -0.1467, 0.18861, -0.14607, 0.067731, -0.017277, 0.0018628),
    4: (61.0867, -0.069896, 0.090321, -0.089621, 0.14192, -0.21798, 0.21664, -0.12742, 0.040765, -0.005474),
    5: (3.6396, -0.02881, 0.017645, 0.23712, -0.90359, 1.9147, -2.4881, 1.9439, -0.8346, 0.15142),
    6: (99.0, -0.060468, -0.016896, 0.20323, -0.79079, 1.65, -2.0769, 1.5656, -0.65312, 0.11614),
    7: (99.0, -0.084837, 0.048704, -0.064423, 0.03897, 0.012505, -0.053853, 0.050226, -0.022023, 0.0038933),
    8: (88.3051, -0.11816, 0.077194, -0.11611, 0.15239, -0.14952, 0.099713, -0.042024, 0.010006, -0.0010224),
    9: (0.0, -0.10343, 0.061703, -0.070554, 0.067818, -0.045081, 0.019994, -0.0055341, 0.00086344, -5.8354e-05),
    10: (14.2917, -0.044185, -0.0018027, 0.0070775, -0.011458, 0.0077018, -0.0028084, 0.00057849, -6.0933e-05, 2.4435e-06),
    11: (-0.8446, 0.021266, -0.020983, 0.018495, -0.011988, 0.0049741, -0.0012136, 0.00016974, -1.2683e-05, 3.9434e-07),
    12: (-3.0421, -0.028075, 0.0037338, 0.0018072, -0.00032317, -3.276e-05, 1.4039e-05, -1.5921e-06, 8.1948e-08, -1.6514e-09),
    13: (99.0, 0.010649, -0.014158, 0.0062346, -0.0017205, 0.00030259, -3.3977e-05, 2.3445e-06, -8.9706e-08, 1.4449e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.629, None),  # 1
    (1.9315, 0.9168, 1.55),
    (8.6639, 0.1038, None),
    (10.9462, 0.3, 1.67),
    (4.2953, 0.381, None),  # 5
    (61.5627, 0.4054, 1.55),
    (595.0604, 0.2844, None),
    (30.1016, 0.37, 1.67),
    (33.0002, 0.545, None),
    (25.077, 0.7972, 1.55),  # 10
    (-2.1097, 0.4798, None),
    (-1.3652, 0.5014, 1.54),
    (-72.3997, 0.6277, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2928, None),  # 15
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
