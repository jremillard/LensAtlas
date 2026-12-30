"""Zoom lens, 5 elements, 6.591 to 18.651 mm, f/3.26 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 4
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d8, d10, d12
    1: (12.04, 5.23, 4.22, 1.001892),
    2: (4.35, 6.65, 8.11, 1.010362),
    3: (0.89, 6.53, 13.55, 0.996846),
}

ASPHERES = {  # surface: K, A4, A6
    1: (-2.4547, 0.000240366, -2.00042e-07),
    2: (2.04972, -8.55954e-05, 1.27083e-05),
    3: (10.3182, 0.000137505, 6.12849e-06),
    5: (-2.88269, 0.00509961, -0.000122449),
    8: (-3.1101, 0.00860077, 0.000282336),
    9: (0.0, 0.000278356, -1.41086e-06),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-8.116, 0.7, 1.48749),  # 1
        (10.415, 0.3, 1.63555),
        (17.645, d3, None),
        (0.0, -0.4, None),
        (4.038, 1.8, 1.801),  # 5
        (-20.533, 0.2, None),
        (42.45, 0.5, 1.92286),
        (4.349, d8, None),
        (70.951, 1.3, 1.7725),
        (-15.868, d10, None),  # 10
        (0.0, 1.3, 1.51633),
        (0.0, d12, None),  # 12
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
