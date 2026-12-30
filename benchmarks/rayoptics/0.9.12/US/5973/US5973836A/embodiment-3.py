"""Telephoto lens, 12 elements, 295.3 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    16: (0.0, -5.5841e-07, -1.9718e-10),
    17: (0.0, -7.0834e-07, -1.1493e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (146.791, 16.0, 1.4952),  # 1
    (-627.872, 0.4, None),
    (131.088, 14.0, 1.4952),
    (-624.766, 2.0, None),
    (-557.094, 3.5, 1.74),  # 5
    (308.127, 78.0, None),
    (-89.99, 1.7, 1.66608),
    (-245.002, 3.365, None),
    (625.958, 5.5, 1.5168),
    (-117.962, 6.0, None),  # 10
    (-2511.111, 5.5, 1.70055),
    (-69.899, 1.5, 1.58913),
    (377.175, 3.0, None),
    (-264.704, 3.34, 1.66998),
    (-100.0, 1.894, 1.6779),  # 15
    (65.865, 3.0, None),
    (100.769, 1.5, 1.4914),
    (99.255, 10.252, None),
    (0.0, 1.6, None),
    (370.033, 1.6, 1.64769),  # 20
    (78.943, 6.0, 1.60311),
    (-89.239, 93.64672, None),  # 22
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
