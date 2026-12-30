"""Wide-angle lens, 6 elements, 2.38 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-79.1625, 0.13578, -0.087228, 0.043936, -0.016053, 0.0040996, -0.00071376, 8.1074e-05, -5.4637e-06, 1.6683e-07),
    2: (-1.0, 0.20684, -0.086779, -0.034474, 0.10101, -0.085789, 0.03745, -0.0090387, 0.0011519, -6.0811e-05),
    3: (-6.681, -0.0060098, -0.10697, 0.026831, -0.13394, 0.18653, 0.13955, -0.3538, 0.21322, -0.043895),
    4: (-54.7003, -0.0017634, -0.081511, -0.031133, 0.050721, 0.42187, -0.72691, 0.35474, 0.12368, -0.11557),
    6: (4.0074, 0.011629, -0.12612, 1.534, -10.738, 41.96, -93.976, 111.38, -54.39, 0.0),
    7: (2.1687, -0.091341, -0.14341, 0.57408, -2.1423, 4.595, -5.7586, 3.2301, 0.19033, -0.75345),
    8: (48.0143, -0.17193, -0.37559, 0.4155, 1.4042, -7.0819, 12.712, -10.874, 3.6811, 0.0),
    9: (62.9164, 0.082106, -0.76033, 1.7627, -2.4324, 2.1361, -1.1615, 0.3554, -0.04647, 0.0),
    10: (-45.6243, 0.090702, -0.42168, 0.80917, -0.7973, 0.35365, 0.03087, -0.10651, 0.043779, -0.0060469),
    11: (-1.4108, 0.16743, -0.2493, 0.22289, -0.1574, 0.088835, -0.035906, 0.0094272, -0.0014317, 9.5349e-05),
    12: (-19.4045, 0.031184, -0.065068, 0.039905, -0.014321, 0.0032814, -0.000487, 4.5451e-05, -2.4271e-06, 5.6537e-08),
    13: (-4.5875, -0.019042, -0.0037221, 0.0034707, -0.0010738, 0.00018736, -2.0042e-05, 1.3014e-06, -4.707e-08, 7.2662e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.735, 0.3503, 1.55),  # 1
    (5.5009, 0.7447, None),
    (2.4892, 0.28, 1.62),
    (5.8102, 0.1432, None),
    (0.0, 0.024, None),  # 5
    (5.4094, 0.651, 1.55),
    (-2.9782, 0.3257, None),
    (-6.767, 0.28, 1.67),
    (-101.1367, 0.1, None),
    (-3.5453, 1.4015, 1.55),  # 10
    (-0.878, 0.03, None),
    (1.9305, 0.5611, 1.65),
    (0.7561, 0.6902, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.598548, None),  # 15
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
