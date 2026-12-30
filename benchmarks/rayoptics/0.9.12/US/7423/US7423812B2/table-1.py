"""Zoom projection lens, 12 elements, 20.45 to 39.6 mm, f/2.29 to 3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d19, d23
    1: (27.18, 38.0, 0.4283658),
    2: (12.9, 49.91, 0.4159468),
    3: (2.52, 66.7, 0.3802708),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (20.0, 5.00621e-05, 5.21431e-09, -6.95822e-10, 4.80824e-12, -5.229e-16),
    4: (5.32239, 2.73787e-05, 1.15978e-07, -4.20733e-09, 3.11199e-11, -7.3559e-14),
    12: (-1.0, -1.59809e-06, 9.99217e-09, -2.99692e-11, 5.22826e-14, 0.0),
    13: (-1.0, 9.37081e-06, 1.55876e-09, -3.114e-11, 6.43611e-14, 0.0),
}  # fmt: skip


def rows(d11, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (21.796, 1.2, 1.84666),  # 1
        (14.729, 4.06, None),
        (63.002, 3.5, 1.7433),
        (32.461, 5.0, None),
        (-31.302, 1.29, 1.713),  # 5
        (49.72, 10.0, 1.78472),
        (-54.353, 3.58, None),
        (-16.129, 2.0, 1.67003),
        (-38.061, 0.72, None),
        (-276.179, 3.71, 1.834),  # 10
        (-43.234, d11, None),
        (28.06, 10.0, 1.5067),
        (-41.292, 8.4, None),
        (-126.548, 3.4, 1.7995),
        (28.571, 8.0, 1.5168),  # 15
        (-38.428, 0.61, None),
        (166.074, 2.0, 1.834),
        (22.399, 8.8, 1.5168),
        (-45.004, d19, None),
        (-100.0, 3.5, 1.71736),  # 20
        (-44.0, 0.7, None),
        (0.0, 3.0, 1.48736),
        (0.0, d23, None),  # 23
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
