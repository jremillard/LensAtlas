"""Projection zoom lens, 14 elements, 22.48 to 46.74 mm, f/2.07 to 2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d12, d14, d19, d24
    1: (34.755, 31.06, 1.936, 16.396, 1.0, 0.8),
    2: (4.63, 1.0, 32.549, 3.241, 15.0, 29.353),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-1.306, -3.94285e-05, 5.7069e-08, -3.05384e-11, -1.74314e-14, 1.62947e-17, 2.37764e-20, -1.98521e-23, -1.48316e-26, 1.36755e-29),
    4: (-1.414, -3.68955e-05, 6.45859e-08, -5.20542e-11, 5.87114e-15, -4.74399e-19, 1.74491e-20, 4.19252e-23, -1.11095e-25, 6.32979e-29),
    15: (-7.273, -3.53136e-05, 1.47743e-08, 3.20907e-10, -6.30916e-12, 4.66587e-14, -1.36759e-16, 1.82597e-28, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d10, d12, d14, d19, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (104.962, 5.0, 1.6295),  # 1
        (39.581, 2.011, None),
        (16.5, 2.778, 1.535),
        (13.103, 29.195, None),
        (-112.551, 2.0, 1.497),  # 5
        (65.032, d6, None),
        (173.671, 8.366, 1.6821),
        (-123.707, 3.149, None),
        (66.777, 5.882, 1.795),
        (237.534, d10, None),  # 10
        (57.059, 8.043, 1.497),
        (-259.062, d12, None),
        (-294.992, 1.2, 1.7609),
        (70.788, d14, None),
        (-34.025, 1.4, 1.5831),  # 15
        (210.141, 1.374, None),
        (94.532, 1.2, 1.5747),
        (36.52, 7.617, 1.497),
        (-24.355, d19, None),
        (-39.46, 1.2, 1.76),  # 20
        (44.268, 5.677, 1.497),
        (-176.04, 0.5, None),
        (120.279, 6.995, 1.795),
        (-47.581, d24, None),
        (54.32, 5.817, 1.497),  # 25
        (981.909, 5.1, None),
        (0.0, 35.54, 1.5168),
        (0.0, 10.36, None),  # 28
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
print(json.dumps(out))
