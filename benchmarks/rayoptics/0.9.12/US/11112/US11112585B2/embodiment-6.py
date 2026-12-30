"""Miniature camera lens, 6 elements, 3.99 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0013, -0.0068281, 0.036876, -0.10835, 0.20766, -0.27063, 0.23469, -0.12954, 0.040847, -0.005623),
    2: (-92.4184, -0.093182, 0.45481, -1.1757, 2.069, -2.5594, 2.1774, -1.2085, 0.39224, -0.056326),
    3: (-0.9519, -0.18854, 0.63093, -1.3921, 2.1696, -2.2841, 1.5713, -0.65704, 0.14565, -0.012118),
    4: (-0.2346, -0.10917, 0.18442, 0.28453, -2.5844, 7.6362, -12.507, 12.004, -6.3134, 1.411),
    5: (-99.0, -0.067554, -0.012717, 0.094002, -0.71702, 2.3115, -4.3263, 4.6922, -2.7405, 0.66704),
    6: (-65.7751, -0.13891, -0.02655, 0.30919, -0.9186, 1.4561, -1.5507, 1.087, -0.43415, 0.07258),
    7: (-66.516, -0.22905, 0.11315, -0.15911, 0.52835, -1.0516, 0.9808, -0.41142, 0.054647, 0.0042529),
    8: (-99.0, -0.17228, 0.059087, -0.059262, 0.23223, -0.42258, 0.38456, -0.19035, 0.049998, -0.0055162),
    9: (97.5088, -0.018275, -0.074312, 0.063354, -0.029358, 0.011803, -0.0093703, 0.0053327, -0.0013474, 0.00012076),
    10: (-7.6476, -0.092252, 0.11344, -0.15259, 0.12508, -0.055374, 0.013872, -0.0019686, 0.00014577, -4.2683e-06),
    11: (-2.3858, -0.12532, 0.035202, -0.0077502, 0.013899, -0.008314, 0.0023103, -0.00034416, 2.6879e-05, -8.7032e-07),
    12: (-11.3089, -0.097087, 0.053126, -0.024378, 0.0086328, -0.002274, 0.00041795, -5.0335e-05, 3.5586e-06, -1.1084e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7072, 0.8521, 1.55),  # 1
    (32.6589, 0.0392, None),
    (4.2892, 0.2, 1.67),
    (2.1492, 0.3628, None),
    (38.3954, 0.5072, 1.55),  # 5
    (-48.6084, 0.1275, None),
    (-57.9518, 0.3, 1.67),
    (-200.0059, 0.2771, None),
    (56.5466, 0.6471, 1.55),
    (-1.4709, 0.3339, None),  # 10
    (-3.1476, 0.3705, 1.54),
    (1.7223, 0.208, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5145, None),  # 14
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
