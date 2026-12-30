"""Zoom lens, 13 elements, 38.999 to 184.2574 mm, f/3.99 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1456, 5.1188, 2.454, 17.9511, 8.058806),
    2: (13.907, 3.4217, 4.1512, 10.2425, 27.9776),
    3: (22.9667, 2.2193, 5.3535, 5.6195, 50.66697),
    4: (30.2305, 1.8932, 5.6796, 1.8932, 74.32712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.7868, -2.12247e-05, -1.34104e-07, 1.82166e-09, -2.87798e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (65.737, 4.039, 1.48749),  # 1
        (-42.8784, 1.389, 1.84666),
        (-70.2484, d3, None),
        (-41.5732, 1.01, 1.835),
        (21.6117, 0.884, None),  # 5
        (18.8002, 3.029, 1.78472),
        (-59.6951, 0.757, None),
        (-21.9524, 1.01, 1.835),
        (706.2746, d9, None),
        (362.5145, 2.146, 1.5168),  # 10
        (-19.9175, d11, None),
        (0.0, 2.272, None),
        (-38.2648, 1.262, 1.69666),
        (-63.1068, 0.884, None),
        (30.704, 3.155, 1.48749),  # 15
        (-15.4556, 1.01, 1.84666),
        (-26.2986, 1.767, None),
        (-35.6782, 1.641, 1.5096),
        (-23.4281, d19, None),
        (-134.0509, 3.282, 1.84666),  # 20
        (-27.2217, 1.08, None),
        (-49.4004, 1.262, 1.835),
        (240.5891, 4.951, None),
        (-15.5276, 1.515, 1.835),
        (-105.0734, d25, None),  # 25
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
