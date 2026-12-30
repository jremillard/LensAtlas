"""Wide-angle lens, 6 elements, 4.54 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.5498, 0.15702, -0.044097, -0.19057, 0.66023, -1.0828, 1.0505, -0.60949, 0.19525, -0.026669),
    2: (2.0184, -0.072322, 0.076426, -0.084804, 0.16439, -0.29637, 0.3214, -0.19753, 0.063962, -0.0086108),
    3: (69.3241, -0.13788, 0.23358, -0.25263, 0.39038, -0.64069, 0.70434, -0.44154, 0.14289, -0.01831),
    4: (2.1132, -0.081382, 0.12884, 0.32738, -1.8106, 4.5897, -6.9562, 6.3463, -3.1905, 0.68076),
    5: (99.0, -0.10897, 0.1814, -0.74952, 1.8467, -2.7642, 2.2996, -0.82621, -0.065988, 0.09328),
    6: (0.0, -0.15415, 0.065239, 0.11192, -0.68431, 1.44, -1.75, 1.258, -0.48868, 0.078214),
    7: (0.0, -0.23331, 0.10573, -0.07171, 0.11222, -0.09307, -0.09253, 0.20692, -0.12098, 0.023324),
    8: (-56.917, -0.17605, 0.072415, -0.12029, 0.2995, -0.41645, 0.32533, -0.14381, 0.033804, -0.0032891),
    9: (0.0, -0.0025313, -0.10973, 0.16627, -0.20723, 0.17422, -0.093195, 0.029814, -0.0051078, 0.00035746),
    10: (-1.3873, 0.037682, -0.056231, 0.059013, -0.05214, 0.030838, -0.010585, 0.0020367, -0.00020468, 8.3654e-06),
    11: (-0.8751, -0.23947, 0.185, -0.10415, 0.042918, -0.01151, 0.0019349, -0.00019722, 1.1169e-05, -2.7015e-07),
    12: (-20.3566, -0.089659, 0.041748, -0.013612, 0.0027224, -0.00028183, 2.0123e-07, 3.2888e-06, -3.1626e-07, 9.6673e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6943, 0.7624, 1.55),  # 1
    (7.0645, 0.1128, None),
    (13.2061, 0.23, 1.67),
    (4.2233, 0.3309, None),
    (17.2472, 0.4845, 1.55),  # 5
    (18.1095, 0.1345, None),
    (13.2929, 0.26, 1.67),
    (18.4064, 0.4011, None),
    (186.4753, 0.5227, 1.55),
    (-2.3676, 0.6167, None),  # 10
    (-5.2067, 0.4489, 1.54),
    (2.1275, 0.5908, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.2448, None),  # 14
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
