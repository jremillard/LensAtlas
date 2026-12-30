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
    2: (0.0519, 0.00059478, -0.0078233, 0.028839, -0.056611, 0.065489, -0.04611, 0.019263, -0.0043807, 0.00041014),
    3: (-97.5379, -0.025842, 0.01353, 0.063401, -0.17194, 0.22652, -0.17839, 0.083754, -0.021569, 0.0023407),
    4: (61.5141, -0.073453, 0.09057, -0.058698, 0.04518, -0.063493, 0.070927, -0.045834, 0.015706, -0.0022187),
    5: (2.9043, -0.033173, 0.024386, 0.23293, -0.91699, 1.9694, -2.5852, 2.0379, -0.88204, 0.16124),
    6: (57.9145, -0.062444, -0.019188, 0.21211, -0.81849, 1.7048, -2.1464, 1.6209, -0.67825, 0.12124),
    7: (98.0, -0.082741, 0.052851, -0.096279, 0.11885, -0.10691, 0.056755, -0.011427, -0.0030364, 0.0014238),
    8: (48.75, -0.12602, 0.10124, -0.16658, 0.22685, -0.22444, 0.14916, -0.062229, 0.014694, -0.0015011),
    9: (0.0, -0.1201, 0.086698, -0.10382, 0.10159, -0.068863, 0.031018, -0.00867, 0.0013539, -9.0512e-05),
    10: (-79.9737, -0.05098, 0.0012144, 0.0063664, -0.011495, 0.0078576, -0.0028662, 0.00058278, -5.9763e-05, 2.2846e-06),
    11: (-0.8121, 0.014472, -0.017712, 0.017262, -0.011178, 0.0045508, -0.0010917, 0.00015063, -1.1134e-05, 3.4342e-07),
    12: (-3.0506, -0.035276, 0.012301, -0.0021766, 0.00070566, -0.00019726, 3.0813e-05, -2.6596e-06, 1.2075e-07, -2.2688e-09),
    13: (95.3686, 0.013558, -0.014511, 0.0062181, -0.0017193, 0.00030518, -3.456e-05, 2.3975e-06, -9.1918e-08, 1.4796e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6281, None),  # 1
    (1.9353, 0.9183, 1.55),
    (8.8587, 0.1049, None),
    (11.2489, 0.3, 1.67),
    (4.2357, 0.372, None),  # 5
    (31.3579, 0.4075, 1.55),
    (-1110.72, 0.3142, None),
    (185.3384, 0.37, 1.67),
    (47.8061, 0.5194, None),
    (15.0356, 0.7947, 1.55),  # 10
    (-2.1944, 0.4786, None),
    (-1.3535, 0.4996, 1.54),
    (-41.5514, 0.6301, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2957, None),  # 15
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
