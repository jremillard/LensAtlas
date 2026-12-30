"""Miniature camera lens, 6 elements, 4.493 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-0.1930358, -0.0215222, 0.1129006, -0.2587966, 0.3415639, -0.22251, 0.06055529, 0.0004957782, 0.001319846),
    3: (11.8323, 0.002021445, -0.06635221, 0.07194713, -0.1063805, 0.1305516, -0.09381796, 0.05644889, -0.03424089),
    4: (16.19284, 0.01158388, -0.3138786, 0.7139515, -1.600715, 2.118413, -1.405571, 0.3807638, -0.03019831),
    5: (-40.61409, 0.06546649, -0.1772491, 0.9468038, -2.56355, 3.347628, -2.167692, 0.616619, -0.04403511),
    6: (0.089288, -0.006637701, -0.01069055, -0.07805679, 0.1979668, -0.2581639, 0.1752749, -0.03985024, -0.001268772),
    7: (35.92794, -0.1117274, 0.7223332, -2.344307, 4.477967, -5.307426, 3.874489, -1.645073, 0.3220765),
    8: (0.559081, 0.04362452, 0.02176404, 0.1249439, -0.3624065, 0.3887047, -0.1985989, 0.03441174, 0.001367139),
    9: (-17.92527, 0.03767878, -0.1729306, -0.007378213, 0.3126428, -0.4012355, 0.2577081, -0.08296832, 0.01004771),
    10: (-0.1360019, 0.03614714, -0.1403008, 0.01687145, 0.02926884, -0.01490104, -0.001821825, 0.002114654, -2.657447e-05),
    11: (-42.95532, -0.01095485, -0.03726687, -0.012227, 0.003224105, 0.002185727, 0.0001375439, -4.334456e-05, -1.949607e-05),
    12: (-2.685485, 0.008474411, -0.3802511, 0.2097975, 0.001021217, -0.02830821, 0.01058191, -0.002181499, 0.0002130987),
    13: (-6.579507, 0.04597701, -0.2292901, 0.1730937, -0.04972236, -0.001068775, 0.004728265, -0.001355649, 0.0001383361),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.099, None),  # 1
    (1.8715, 0.742, 1.53391),
    (5.6301, 0.206, None),
    (7.0098, 0.35, 1.63351),
    (2.4863, 0.113, None),  # 5
    (3.8459, 0.567, 1.53391),
    (-10.1985, 0.473, None),
    (-2.8531, 0.513, 1.53391),
    (-1.9567, 0.1, None),
    (4.6126, 0.485, 1.63351),  # 10
    (2.9198, 0.377, None),
    (4.1246, 0.659, 1.53391),
    (1.6973, 0.7, None),
    (0.0, 0.11, 1.51633),
    (0.0, 0.116, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
