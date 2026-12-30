"""Projection lens, 4 elements, 9.9 mm, f/2.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00015704, -2.031e-05, 6.7153e-07, -6.0498e-09),
    10: (0.0, -8.9793e-05, -2.0432e-05, 5.4839e-07, -4.3011e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (55.056, 1.46, 1.8467),  # 1
    (-35.362, 0.9, None),
    (0.0, 2.82, None),
    (0.0, 2.09, None),
    (-4.332, 0.6, 1.8467),  # 5
    (68.788, 0.39, None),
    (-19.133, 2.97, 1.7725),
    (-5.213, 0.1, None),
    (14.091, 3.21, 1.6935),
    (-18.318, 1.71, None),  # 10
    (0.0, 12.0, 1.7725),
    (0.0, 2.1, 1.5163),
    (0.0, -0.003892816, None),  # 13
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
