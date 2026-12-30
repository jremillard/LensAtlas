"""Projection lens, 6 elements, 16.518 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 3.38886e-05, -5.04275e-07, 3.34595e-09, -4.69362e-12, -7.67816e-14, 4.49334e-16, -7.46951e-19),
    3: (-0.639685, 3.263e-05, -3.43821e-07, -7.72822e-09, 2.09542e-10, -2.12849e-12, 9.71065e-15, -1.57352e-17),
    13: (0.0, -2.13024e-05, 6.94328e-08, -2.11364e-09, 1.53173e-11, -1.09959e-13, 4.78309e-16, -9.75869e-19),
    14: (0.0, -2.89067e-06, 1.14908e-07, -2.71595e-09, 1.85619e-11, -9.36804e-14, 2.88001e-16, -4.40506e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (341.23, 2.0, 1.5251),
    (11.55, 16.38631, None),
    (0.0, 12.004, None),
    (43.57, 5.253, 1.8503),  # 5
    (-74.49, 9.35832, None),
    (0.0, 3.528, None),
    (1604.82, 6.883, 1.4875),
    (-17.39, 1.104, 1.8467),
    (98.09, 5.554, None),  # 10
    (44.04, 6.699, 1.5163),
    (-28.65, 5.638, None),
    (58.61, 5.113, 1.5251),
    (-66.62, 5.0, None),
    (0.0, 0.00019, None),  # 15
    (0.0, 25.0, 1.5168),
    (0.0, 5.51318, None),
    (0.0, -0.027, None),  # 18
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
