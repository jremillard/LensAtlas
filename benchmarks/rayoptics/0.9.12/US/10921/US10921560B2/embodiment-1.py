"""Wide-angle lens, 5 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.3325, -0.058555, 0.86024, -11.997, 92.457, -435.89, 1266.4, -2213.3, 2131.3, -868.83),
    3: (-42.4702, 0.028296, -2.2745, 27.48, -200.73, 892.29, -2454.7, 4074.2, -3736.0, 1452.4),
    4: (21.1906, -0.20736, 1.0529, -8.6469, 48.4, -189.68, 481.3, -747.0, 642.77, -235.07),
    5: (24.6215, -0.1577, 0.14602, 0.67657, -4.4322, 10.498, -13.518, 10.585, -4.9644, 1.0789),
    6: (-94.8027, -0.025081, -0.70138, 3.48, -9.3165, 14.395, -12.625, 6.0002, -1.3196, 0.073809),
    7: (0.4522, 0.17448, -1.302, 2.4663, -2.8381, 2.1569, -1.013, 0.22258, 0.0, 0.0),
    8: (9.825, 0.39027, -1.6664, 3.5613, -6.6358, 10.268, -10.462, 6.34, -2.0797, 0.28471),
    9: (-3.8134, 0.086878, -0.37594, 0.68801, -1.2486, 1.8577, -1.5726, 0.7204, -0.16927, 0.016099),
    10: (-0.0426, 0.25984, -0.89731, 1.5984, -1.6883, 1.1051, -0.44707, 0.10887, -0.014664, 0.00084227),
    11: (-2.1268, -0.23623, 0.17748, -0.090375, 0.028762, -0.0055517, 0.0006345, -4.6846e-05, 3.2829e-06, -1.8006e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.0751, None),  # 1
    (2.1064, 0.3999, 1.55),
    (-327.9802, 0.3567, None),
    (-4.716, 0.24, 1.67),
    (12.095, 0.0629, None),  # 5
    (12.3975, 0.7224, 1.55),
    (-2.5649, 0.182, None),
    (-4.2325, 0.4816, 1.55),
    (-0.9969, 0.4668, None),
    (-1.8535, 0.3068, 1.55),  # 10
    (1.5773, 0.4138, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3793, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
