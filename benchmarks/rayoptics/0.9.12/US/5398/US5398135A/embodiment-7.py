"""Zoom lens, 7 elements, 38.7 to 103 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.0, 7.5656),
    2: (8.08, 29.62438),
    3: (3.8, 65.94133),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.738187, 9.32458e-06, 1.95618e-08, -2.51103e-10, 2.16283e-11),
    10: (0.154863, -6.17083e-06, 1.72522e-07, -2.64494e-09, 1.08389e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (20.0, 2.37, 1.54814),  # 1
        (59.494, 1.56, None),
        (-18.984, 2.31, 1.883),
        (78.442, 1.98, None),
        (80.501, 2.89, 1.49831),  # 5
        (-24.731, 1.05, None),
        (34.596, 3.34, 1.497),
        (-19.303, d8, None),
        (-61.429, 2.99, 1.54072),
        (-17.536, 2.26, None),  # 10
        (-17.571, 1.5, 1.755),
        (-223.793, 3.88, None),
        (-13.226, 1.5, 1.497),
        (-36.391, d14, None),  # 14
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
