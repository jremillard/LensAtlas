"""Miniature camera lens, 4 elements, 5.14 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (4.2272, -0.00084154, 0.033644, -0.016878, 0.0071535),
    5: (-1.5523, 0.022157, -0.011749, 0.0037361, 0.0),
    6: (-19420.0, 0.083063, -0.032821, 0.0079071, -0.0009484),
    7: (-11.829, -0.02858, 0.026824, -0.0046918, 0.00011729),
    8: (-2.8662, -0.034945, 0.0064171, -0.00038843, 0.0),
    9: (-3.1664, -0.030308, 0.0037325, -0.00016144, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (2.7108, 1.0603, 1.58313),
    (-8.342, 0.2982, None),
    (-3.2482, 0.6, 1.57268),
    (4.6789, 0.2875, None),  # 5
    (-38.8125, 1.0811, 1.50913),
    (-2.8236, 0.11, None),
    (1.8103, 0.8, 1.50913),
    (1.5676, 1.6, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.5119, None),  # 11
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
