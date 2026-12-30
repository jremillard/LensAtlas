"""Telephoto lens, 4 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6
    6: (0.0, 0.076013, 0.35469, 0.63098),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0263, None),  # 1
    (0.0, 0.0876, 1.51633),
    (0.0, 0.1927, None),
    (0.0, 0.0876, 1.51633),
    (0.0, 0.0964, None),  # 5
    (0.6745, 0.1734, 1.7859),
    (5.9213, 0.0436, None),
    (-1.123, 0.0701, 1.78472),
    (0.6375, 0.0816, None),
    (3.41, 0.1165, 1.883),  # 10
    (-1.1935, 0.0392, None),
    (3.1698, 0.0788, 1.6968),
    (-1.4952, 0.2134, None),
    (0.0, 0.0964, 1.52),
    (0.0, 0.0175, None),  # 15
    (0.0, 0.1209, 1.54869),
    (0.0, 0.1577, 1.54869),
    (0.0, 0.1323, 1.54869),
    (0.0, 0.0175, None),
    (0.0, 0.3153, 1.8061),  # 20
    (0.0, 0.035, 1.51633),
    (0.0, 0.022621, None),  # 22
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
                coefs=[*terms],  # starts with r^2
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
