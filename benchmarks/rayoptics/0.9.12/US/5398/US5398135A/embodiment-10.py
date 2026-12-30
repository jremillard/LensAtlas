"""Zoom lens, 7 elements, 38.7 to 102.8 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (13.64, 8.196982),
    2: (7.56, 28.91361),
    3: (3.8, 62.96661),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.965458, 1.31248e-05, 1.8698e-08, -1.66458e-09, 6.14529e-11),
    9: (-120.45816, 2.01674e-05, 2.22357e-07, 8.78361e-09, -6.15904e-11),
    10: (-0.239028, 8.17941e-06, 1.57832e-07, -6.02458e-09, 7.25106e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (20.151, 2.44, 1.54814),  # 1
        (78.281, 1.5, None),
        (-18.453, 1.5, 1.883),
        (70.953, 1.4, None),
        (35.984, 3.12, 1.49831),  # 5
        (-25.897, 1.42, None),
        (47.279, 3.09, 1.497),
        (-18.029, d8, None),
        (-64.626, 3.38, 1.54072),
        (-16.167, 1.65, None),  # 10
        (-13.2, 1.5, 1.755),
        (-39.102, 3.06, None),
        (-12.13, 1.5, 1.497),
        (-57.668, d14, None),  # 14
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
