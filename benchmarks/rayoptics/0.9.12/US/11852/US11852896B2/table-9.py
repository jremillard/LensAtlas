"""Telephoto lens, 7 elements, 19.0095 mm, f/3.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.68631, 0.00026, -1e-05, 0.0, 0.0, 0.0),
    5: (-2.34166, 0.00075, -2e-05, 0.0, 0.0, 0.0),
    6: (-99.0, -0.00146, 0.00012, 0.0, 0.0, 0.0),
    7: (0.0721, -0.00325, 3e-05, -1e-05, 0.0, 0.0),
    8: (0.06836, -0.00275, 0.00019, -1e-05, 0.0, 0.0),
    9: (-4.00987, -0.00302, 0.0003, -2e-05, 0.0, 0.0),
    10: (3.54991, -0.00262, -5e-05, 4e-05, -1e-05, 0.0),
    11: (-0.09767, -0.00599, 0.00033, 0.0001, 2e-05, -1e-05),
    12: (-0.62797, -0.00531, 0.00017, 6e-05, 1e-05, 0.0),
    13: (-21.9438, -0.00383, -0.0001, 2e-05, 1e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.5, 1.723),  # 1
    (0.0, 5.5, 1.723),
    (0.0, 3.0, None),
    (5.07, 2.2, 1.537),
    (-12.96, 0.065, None),  # 5
    (359.79, 1.151, 1.621),
    (3.92, 1.4, None),
    (4.6, 1.2, 1.679),
    (14.16, 0.111, None),
    (11.34, 0.5, 1.621),  # 10
    (3.07, 1.5, None),
    (6.98, 0.899, 1.547),
    (30.81, 8.459, None),
    (0.0, 0.21, 1.519),
    (0.0, 0.762, None),  # 15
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
