"""Miniature camera lens, 6 elements, 3.07 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.3248, 0.0052927, 0.21309, -0.98985, 1.0093, 2.0282, -3.6199),
    3: (-0.71896, -0.063827, 0.043596, 0.30858, -1.2847, 0.66948, -0.34242),
    4: (-1.0, -0.15463, 0.55086, -1.1478, 1.0977, 0.014439, -1.9141),
    5: (-1.0, -0.25645, 0.38028, -0.24809, 0.02853, -0.27697, 0.11117),
    6: (-29.829, -0.17796, 0.00089247, 0.084462, -0.14847, -0.11046, 0.12588),
    7: (-0.089756, -0.025449, -0.17415, 0.04258, -0.0028959, -0.0010789, 0.0021627),
    8: (-1.7363, 0.35816, -0.88064, 1.1289, -0.92844, 0.59843, -0.19897),
    9: (-2.9026, 0.1322, -0.2758, 0.32915, -0.24342, 0.13126, -0.03231),
    10: (-0.808, -0.16181, 0.1703, -0.092404, 0.014996, 0.00082524, -0.00044294),
    11: (-5.7893, -0.067853, -0.00088065, 0.10513, -0.086056, 0.025943, -0.0027224),
    12: (-30.0, -0.12481, 0.03372, -0.0061272, 0.00056024, 0.00018549, -3.5109e-05),
    13: (-4.3731, -0.07724, 0.023724, -0.0061096, 0.0011147, -0.00013024, 6.9135e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.097, None),  # 1
    (2.044, 0.391, 1.544),
    (8.896, 0.144, None),
    (-40.716, 0.24, 1.65),
    (9.801, 0.115, None),  # 5
    (3.745, 0.466, 1.544),
    (-8.681, 0.358, None),
    (-0.764, 0.24, 1.65),
    (-1.272, 0.05, None),
    (4.231, 0.82, 1.535),  # 10
    (-0.957, 0.141, None),
    (2.85, 0.359, 1.535),
    (0.678, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.353, None),  # 15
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
