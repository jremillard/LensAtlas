"""Camera lens, 8 elements, 4.46 mm, f/1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0639, 0.000459, 0.007017, -0.01494, 0.013971, 0.004425, -0.02411, 0.022876, -0.00963, 0.001497),
    2: (-56.1091, -0.03168, 0.094563, -0.14831, 0.1344, -0.04992, -0.02788, 0.038599, -0.01595, 0.002387),
    3: (-70.6432, -0.05425, 0.11418, -0.17162, 0.21217, -0.19315, 0.13748, -0.07679, 0.029472, -0.00521),
    4: (4.4587, -0.06342, 0.02736, -0.00834, 0.01727, -0.10109, 0.24995, -0.28539, 0.15686, -0.0317),
    5: (-99.0, -0.03406, -0.08587, 0.015314, 0.37141, -1.4721, 2.7737, -2.8223, 1.5013, -0.3268),
    6: (23.182, 0.17049, -0.81119, 0.97991, -0.26757, -0.47872, 0.74366, -0.7641, 0.505, -0.13599),
    7: (53.5095, 0.14509, -0.63055, 0.44054, 0.70957, -1.2692, 0.81107, -0.46451, 0.3198, -0.09925),
    8: (47.9762, -0.21533, 0.78195, -1.7842, 2.2551, -1.5665, 0.65976, -0.3565, 0.23189, -0.06227),
    9: (-93.2381, -0.25559, 0.99844, -2.153, 2.6474, -2.0554, 1.1949, -0.66783, 0.30216, -0.06376),
    10: (99.0, -0.07672, 0.37066, -0.77486, 0.88625, -0.60014, 0.23265, -0.04279, 0.000337, 0.000725),
    11: (-20.3423, -0.05103, 0.073904, -0.1719, 0.22408, -0.19478, 0.10377, -0.03093, 0.00391, 0.0),
    12: (-26.5637, 0.057077, -0.13412, 0.13197, -0.08422, 0.033763, -0.0082, 0.001103, -6.3e-05, 0.0),
    13: (-3.5022, 0.085567, -0.17959, 0.15638, -0.09443, 0.037044, -0.00864, 0.001078, -5.5e-05, 0.0),
    14: (-99.0, 0.046062, -0.08778, 0.05799, -0.02574, 0.007065, -0.00107, 7.76e-05, -1.8e-06, 0.0),
    15: (-18.2402, -0.10591, -0.02527, 0.045853, -0.02129, 0.00535, -0.00078, 6.14e-05, -2e-06, 0.0),
    16: (-0.8295, -0.18874, 0.076906, -0.02765, 0.007431, -0.00133, 0.000144, -8.5e-06, 2.08e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8338, 0.77, 1.55),  # 1
    (58.5075, 0.0333, None),
    (7.917, 0.248, 1.65),
    (3.1517, 0.4481, None),
    (50.171, 0.3283, 1.55),  # 5
    (-6.1349, 0.0256, None),
    (-9.0427, 0.2387, 1.55),
    (-8.7437, 0.0724, None),
    (-6.6008, 0.2392, 1.66),
    (-28.3596, 0.3031, None),  # 10
    (6.2815, 0.4048, 1.55),
    (4.5123, 0.1578, None),
    (6.6387, 0.5719, 1.65),
    (9.4187, 0.1407, None),
    (2.8866, 0.6364, 1.54),  # 15
    (1.6959, 0.3515, None),
    (0.0, 0.1155, 1.52),
    (0.0, 0.3288, None),  # 18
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
