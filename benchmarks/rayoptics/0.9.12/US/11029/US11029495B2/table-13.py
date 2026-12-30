"""Miniature camera lens, 5 elements, 5.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.149, -0.0054172, -0.046539, 0.13606, -0.26658, 0.24373, -0.037179, -0.13302, 0.11069, -0.028823),
    2: (-40.8121, -0.01775, 0.38349, -1.0983, 1.6322, -1.1175, -0.27514, 1.0907, -0.74545, 0.17606),
    3: (14.441, -0.1516, 0.50575, -0.087047, -4.7523, 17.942, -33.972, 36.779, -21.643, 5.3753),
    4: (0.5159, -0.12117, 0.97992, -6.412, 46.801, -221.86, 652.54, -1149.7, 1114.0, -455.44),
    6: (99.0, 0.28488, -0.85009, 9.5713, -65.705, 282.17, -767.34, 1281.6, -1198.6, 480.45),
    7: (-7.4316, 0.27818, 0.75363, -9.5185, 64.996, -274.12, 718.46, -1140.8, 1003.9, -375.44),
    8: (13.8082, -0.041363, 0.24689, -0.69923, 1.0112, -0.86168, 0.44494, -0.1355, 0.022351, -0.0015447),
    9: (-18.7382, -0.11163, 0.073789, 0.0086553, -0.10938, 0.11947, -0.069113, 0.024243, -0.0047224, 0.00038182),
    10: (-16.4289, -0.093521, -0.81453, 2.1171, -2.4469, 1.6082, -0.63783, 0.15169, -0.019987, 0.0011243),
    11: (-99.0, -0.041453, -0.46732, 0.90508, -0.81452, 0.42803, -0.13894, 0.027489, -0.0030409, 0.00014406),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3694, 0.905, 1.55),  # 1
    (-9.5153, 0.06, None),
    (4.5123, 0.24, 1.67),
    (1.5656, 0.3066, None),
    (0.0, 0.005, None),  # 5
    (-79.7971, 0.24, 1.55),
    (4.3318, 1.2927, None),
    (-6.9617, 0.5528, 1.65),
    (-4.4877, 0.1559, None),
    (-3.5652, 0.33, 1.54),  # 10
    (-29.4483, 0.2588, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3931, None),  # 13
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
