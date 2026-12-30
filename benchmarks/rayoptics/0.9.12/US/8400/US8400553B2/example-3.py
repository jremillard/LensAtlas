"""Miniature camera lens, 4 elements, 3.68 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.6933, -0.01982347, -0.0112844, -0.01567235, -0.006178335, 0.01749105),
    2: (-1.167558, 0.0159991, -0.04064795, 0.03352266, -0.0121428, -0.01006623),
    3: (0.0, -0.03913241, 0.01631289, 0.02386324, -0.01236788, -0.003679856),
    4: (-4.738156, 0.003956638, 0.003311654, 0.004306901, 5.511591e-05, -0.0009669965),
    5: (-72.36516, 0.04017278, -0.0132723, 0.002819702, -0.0001327344, 2.899918e-05),
    6: (-3.847234, -0.02870256, 0.01816544, -0.00462433, 0.001937123, -0.000259399),
    7: (-3.251764, -0.07240318, 0.01223459, -3.295439e-05, -0.0001038379, 4.741003e-06),
    8: (-4.337747, -0.04091895, 0.008366574, -0.001642497, 0.0001736946, -6.521814e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.5785, 1.075, 1.5311),  # 1
    (-2.0134, 0.099, None),
    (-168.4462, 0.587, 1.607),
    (1.9062, 0.552, None),
    (-6.3557, 0.911, 1.5311),  # 5
    (-1.2544, 0.099, None),
    (3.0543, 0.741, 1.5311),
    (1.0519, 0.842, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.042036, None),  # 10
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
