"""Miniature camera lens, 4 elements, 1.26 mm, f/1.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.063  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.6067, 0.0090896, -0.0018572, 0.00022576, -1.6382e-05, 6.9608e-07, -1.5659e-08, 1.3773e-10),
    2: (-1.8581, 0.066559, 0.01105, -0.011686, 0.0015893, 0.0013646, -0.0005314, 5.1939e-05),
    3: (0.0, -0.015764, 0.076595, -0.10538, 0.091548, -0.045284, 0.01106, -0.0010276),
    4: (0.0, 0.036271, 0.035495, 0.024384, -0.098866, 0.13796, -0.08195, 0.018408),
    6: (-199.6758, -0.0034757, -0.0023235, 0.009988, -0.011401, 0.0058129, -0.0013271, 0.00010943),
    7: (-0.0962, -0.0019772, -0.0048667, 9.1691e-05, 0.0011064, -0.00070374, 3.6071e-05, 2.807e-05),
    8: (-23.6703, 0.0084778, 0.00067589, -0.00048631, 0.00050058, -0.0002136, 3.9971e-05, -3.0084e-06),
    9: (0.0, 0.02608, -0.0010049, 0.0010938, -0.00019456, 5.4199e-05, -1.5228e-05, 1.2409e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.1465, 1.0, 1.53),  # 1
    (1.3397, 2.1678, None),
    (30.6353, 0.3, 1.62),
    (13.5325, 0.5548, None),
    (0.0, 0.3573, None),  # 5
    (30.5977, 1.0396, 1.53),
    (-2.4003, 0.666, None),
    (7.4365, 1.3874, 1.62),
    (-2.7699, 1.7089, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.6082, None),  # 11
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
