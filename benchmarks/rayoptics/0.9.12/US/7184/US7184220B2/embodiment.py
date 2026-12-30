"""Zoom lens for a one-chip projector, 28 to 34 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (12.29, 0.548),
    2: (6.36, 2.608),
    3: (3.07, 3.987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -8.6622e-05, 1.9452e-06, -4.576e-08, 4.814e-10),
    12: (0.0, -4.9112e-05, 1.7564e-06, -4.1212e-08, 4.0805e-10),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (43.018, 1.6, 1.72825),  # 1
        (18.452, 5.89, None),
        (-69.203, 1.5, 1.48749),
        (25.395, 1.49, None),
        (26.677, 4.55, 1.834),  # 5
        (185.001, d6, None),
        (25.331, 3.92, 1.6968),
        (406.287, 3.0, None),
        (30.023, 2.92, 1.7432),
        (119.757, 5.53, None),  # 10
        (-27.655, 1.0, 1.80518),
        (26.573, 1.93, None),
        (126.608, 3.73, 1.7432),
        (-17.87, 28.52, None),
        (0.0, 3.0, 1.48749),  # 15
        (0.0, d16, None),  # 16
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
