"""Zoom lens, 7 elements, 7.955 to 22.81 mm, f/2.77 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (19.3, 7.58, 3.94),
    2: (9.23, 15.72, 2.87),
    3: (2.6, 26.44, 3.37),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.254, -0.000157068, -7.03663e-07, -6.21608e-08, 8.63731e-11),
    6: (-14.647, -0.000281562, 2.53496e-06, 0.0, 0.0),
    7: (-0.457, -0.000218416, 3.45777e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (99.854, 1.15, 1.7433),  # 1
        (6.909, 3.5, None),
        (13.258, 1.72, 1.84666),
        (26.361, d4, None),
        (0.0, 0.8, None),  # 5
        (42.151, 1.7, 1.58313),
        (-24.61, 0.1, None),
        (6.884, 2.08, 1.6935),
        (14.727, 1.93, 1.84666),
        (5.571, 1.31, None),  # 10
        (172.624, 1.5, 1.48749),
        (-16.216, d12, None),
        (18.049, 2.29, 1.48749),
        (-94.258, d14, None),
        (0.0, 1.3, 1.54771),  # 15
        (0.0, 0.8, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),  # 18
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
print(json.dumps(out))
