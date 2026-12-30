"""Miniature camera lens, 7 elements, 4.09 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-13.2467, 0.19814, -0.32292, 0.4417, -0.50199, 0.38645, -0.19113, 0.05837, -0.010008, 0.000738),
    2: (-16.6966, 0.019347, -0.20791, 0.21158, -0.22213, 0.38643, -0.43362, 0.26909, -0.08743, 0.01158),
    3: (-15.9894, 0.005462, -0.16261, 0.20462, -0.4041, 0.93159, -1.109, 0.69077, -0.22074, 0.028851),
    4: (-3.8063, -0.055429, 0.074454, -0.26843, 0.51903, -0.54114, 0.30561, -0.086402, 0.0091107, 0.00015514),
    5: (60.8975, -0.08304, 0.14005, -0.45056, 1.0351, -1.6429, 1.754, -1.1795, 0.45306, -0.076055),
    6: (-21.1573, 0.10173, -0.16113, 0.22797, -0.29521, 0.22019, 0.036486, -0.17295, 0.10809, -0.022411),
    7: (-55.3305, -0.046717, 0.15938, -0.64159, 1.4931, -2.2408, 2.1013, -1.1606, 0.34272, -0.041659),
    8: (7.2462, -0.1396, 0.43043, -1.5257, 3.1574, -4.1823, 3.5472, -1.8328, 0.52195, -0.06262),
    9: (-19.135, -0.05267, 0.31052, -1.0896, 2.0674, -2.5523, 2.0229, -0.97433, 0.2574, -0.028478),
    10: (-69.5573, 0.048803, -0.23454, 0.43454, -0.5173, 0.37797, -0.16879, 0.044686, -0.0064174, 0.00038473),
    11: (-26.2515, 0.22435, -0.51892, 0.64322, -0.66872, 0.51477, -0.26519, 0.083743, -0.01444, 0.0010365),
    12: (-45.7656, 0.11866, -0.15603, 0.010317, 0.067512, -0.055647, 0.02228, -0.0049504, 0.00058021, -2.7914e-05),
    13: (-8.4429, -0.32033, 0.13105, 0.017158, -0.088439, 0.070055, -0.027323, 0.0057926, -0.00063882, 2.8754e-05),
    14: (-4.2975, -0.243, 0.16952, -0.096721, 0.038326, -0.0099892, 0.0016435, -0.00016259, 8.7887e-06, -1.9893e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.92, 0.5125, 1.55),  # 1
    (2.4565, 0.1136, None),
    (2.6769, 0.5023, 1.55),
    (-7.7388, 0.0597, None),
    (11.6022, 0.3564, 1.67),  # 5
    (2.5649, 0.3658, None),
    (7.9941, 0.3109, 1.65),
    (7.4126, 0.1024, None),
    (3.8549, 0.305, 1.55),
    (5.7096, 0.2171, None),  # 10
    (2.6512, 0.296, 1.65),
    (3.3256, 0.347, None),
    (1.616, 0.4066, 1.55),
    (1.0976, 0.2201, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.6446, None),  # 16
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
