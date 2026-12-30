"""Projection lens, 8 elements, 6 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    3: (-1.0, 0.011694, -0.00076083, -0.00037624, -2.5041e-05, 3.1362e-05, 4.9472e-06, -9.7992e-07, -4.8235e-07, -3.5286e-08, 2.5192e-08, 7.9011e-09, -1.5843e-09),
    4: (-1.0, 0.011261, -9.1131e-05, -0.00056267, 5.0774e-06, 2.2289e-05, 5.2798e-06, -1.1635e-06, -7.1628e-07, -1.72e-08, 6.0047e-08, 1.7823e-08, -5.3066e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.705, 0.8, 1.74),  # 1
    (4.353, 1.283, None),
    (24.46, 0.8, 1.491),
    (9.115, 2.066, None),
    (25.576, 7.467, 1.7618),  # 5
    (-9.353, 4.271, None),
    (92.133, 0.8, 1.8348),
    (8.567, 2.0, None),
    (17.311, 3.0, 1.4875),
    (-7.889, 1.45, None),  # 10
    (48.501, 0.8, 1.8467),
    (9.976, 3.0, 1.497),
    (-18.39, 0.1, None),
    (16.077, 2.0, 1.4875),
    (-54.42, 2.5, None),  # 15
    (0.0, 11.5, 1.9037),
    (0.0, 2.1, 1.5163),
    (0.0, 0.199, None),
    (0.0, -0.001513542, None),  # 19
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
