"""Miniature camera lens, 6 elements, 6.13 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0588, -0.0030735, 0.00083886, -0.00032023, -0.010327, 0.020588, -0.01817, 0.008371, -0.0019391, 0.00017522),
    3: (0.0, 0.036958, -0.052383, 0.03165, 0.045186, -0.097604, 0.078565, -0.032874, 0.0070414, -0.00060868),
    4: (-12.169, 0.0094064, -0.014991, -0.099441, 0.40224, -0.62289, 0.52336, -0.25138, 0.064845, -0.0069718),
    5: (0.0, -0.025637, 0.075971, -0.31562, 0.90513, -1.4242, 1.3217, -0.72196, 0.21415, -0.026555),
    6: (6.7955, -0.01331, -0.018749, 0.2121, -0.54697, 0.88032, -0.88833, 0.54579, -0.18657, 0.027226),
    7: (0.0, -0.074375, 0.057982, -0.10353, 0.24048, -0.35628, 0.30253, -0.14123, 0.029003, -0.00074258),
    8: (0.0, -0.20302, -0.053386, 0.19761, -0.47252, 0.68518, -0.524, 0.11995, 0.063379, -0.027946),
    9: (0.0, -0.17217, 0.040416, -0.035664, 0.095485, -0.090377, 0.045832, -0.019117, 0.0097436, -0.0024083),
    10: (0.0, -0.39048, 0.34705, 0.16512, -2.1423, 5.069, -6.4324, 4.7302, -1.6231, -0.35606),
    11: (-1.0, -0.43315, 0.6416, -0.76647, 0.48648, 0.068963, -0.4551, 0.46918, -0.28042, 0.11128),
    12: (0.0, -0.12059, 0.13991, 0.015745, -0.22665, 0.30161, -0.22698, 0.11425, -0.040524, 0.010285),
    13: (0.0, -0.13622, 0.15364, -0.18494, 0.21387, -0.18693, 0.11493, -0.049824, 0.015388, -0.0033947),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (1.9042, 0.8703, 1.55),
    (-35.5909, 0.1, None),
    (7.3528, 0.2598, 1.68),
    (3.0674, 0.5538, None),  # 5
    (6.1984, 0.6038, 1.54),
    (3.9307, 0.3659, None),
    (5.4796, 0.2537, 1.67),
    (5.3343, 0.6943, None),
    (4.3239, 0.3188, 1.54),  # 10
    (1.7893, 0.3416, None),
    (23.1951, 0.8507, 1.68),
    (-149.5133, 0.1, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4133, None),  # 15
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
