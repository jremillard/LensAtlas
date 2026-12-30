"""Infrared lens with four plastic lenses, 4 elements, 3.4 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.308, -0.011613, -0.0014561, -0.0026458, -0.0033318, 0.00044154, 0.00038766, -0.0003153),
    2: (-0.46955, -0.035468, -0.019485, 0.0038165, -0.0050363, -0.00029406, 0.00059903, 8.3576e-05),
    4: (-1.1646, -0.039067, 0.04122, -0.1283, 0.13096, -0.088544, 0.033049, -0.0054036),
    5: (8.2438, -0.003681, -0.029143, 0.0076634, -0.019227, 0.0088583, -3.8361e-05, -0.00054451),
    6: (-18.899, -0.019868, -0.00017418, 0.054018, -0.11186, 0.086873, -0.032033, 0.0045782),
    7: (-1.4412, 0.098755, -0.099269, 0.09644, -0.074318, 0.035141, -0.0086402, 0.00088224),
    8: (-15.073, -0.048207, -0.0053617, 0.0057067, 0.00045852, -0.00072547, 0.00014404, -8.9727e-06),
    9: (-5.4988, -0.023317, -0.0097566, 0.0079585, -0.0025121, 0.00041486, -3.6105e-05, 1.3025e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.259, 0.434, 1.6204),  # 1
    (3.239, 0.162, None),
    (0.0, 0.244, None),
    (3.288, 0.557, 1.6204),
    (9.145, 1.021, None),  # 5
    (-3.521, 0.513, 1.6204),
    (-1.305, 0.052, None),
    (3.005, 0.661, 1.6204),
    (1.128, 0.828, None),
    (0.0, 0.3, 1.51),  # 10
    (0.0, 0.15, None),  # 11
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
