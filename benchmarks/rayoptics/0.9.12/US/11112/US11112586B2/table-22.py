"""Miniature camera lens, 7 elements, 4.52 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0822, -0.013295, 0.020858, -0.062458, 0.089521, -0.079984, 0.042681, -0.013169, 0.0021375, -0.00013859),
    2: (-26.1242, 0.011726, -0.084898, 0.27958, -0.58061, 0.71682, -0.53034, 0.23387, -0.05723, 0.0060235),
    3: (17.783, 0.023988, -0.071634, 0.23363, -0.51718, 0.66876, -0.51101, 0.23199, -0.059005, 0.0065904),
    4: (-83.6657, -0.068646, 0.1614, -0.25715, 0.18836, 0.044809, -0.2081, 0.17174, -0.064309, 0.0095962),
    6: (-0.7483, -0.14646, 0.18545, -0.30804, 0.41628, -0.33529, 0.13175, -0.0049213, -0.013164, 0.0029689),
    7: (0.5827, -0.05762, -0.073962, 0.49745, -1.6727, 3.496, -4.5261, 3.4973, -1.4672, 0.25498),
    8: (69.338, 0.028697, -0.025309, -0.023749, 0.25848, -0.81068, 1.3591, -1.305, 0.69491, -0.15899),
    9: (99.0, -0.014398, 0.14957, -0.63923, 1.6092, -2.5109, 2.3908, -1.2975, 0.33693, -0.019125),
    10: (0.1766, -0.075909, 0.0031761, -0.04965, 0.0056303, 0.19733, -0.56359, 0.67182, -0.39339, 0.091211),
    11: (87.524, -0.063707, -0.08536, 0.29099, -0.62969, 0.85679, -0.75709, 0.42058, -0.13448, 0.019183),
    12: (-99.0, -0.039035, -0.030029, -0.059573, 0.17525, -0.25093, 0.20702, -0.10137, 0.027251, -0.0030441),
    13: (3.7443, 0.021605, -0.05253, 0.044468, -0.037351, 0.02353, -0.010041, 0.0027678, -0.00043842, 2.9769e-05),
    14: (-0.0042, -0.084398, 0.042442, -0.011193, 0.002438, -0.00042754, 5.283e-05, -4.1339e-06, 1.817e-07, -3.4016e-09),
    15: (-0.0188, -0.11088, 0.048335, -0.017219, 0.0043209, -0.00074196, 8.3556e-05, -5.8032e-06, 2.2376e-07, -3.6645e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9448, 0.7061, 1.55),  # 1
    (7.1973, 0.0303, None),
    (8.8626, 0.3949, 1.55),
    (12.8022, 0.109, None),
    (0.0, -0.079, None),  # 5
    (3.2838, 0.235, 1.67),
    (2.2979, 0.1457, None),
    (9.4897, 0.3826, 1.54),
    (5599.5959, 0.3205, None),
    (-11.5009, 0.4049, 1.67),  # 10
    (-12.4243, 0.3176, None),
    (120.9905, 0.4314, 1.65),
    (-6.0921, 0.8756, None),
    (-4.1748, 0.4441, 1.54),
    (3.4064, 0.2843, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.1872, None),  # 17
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
