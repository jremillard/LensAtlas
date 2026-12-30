"""Zoom lens, 6 elements, 4.4 to 8.8 mm, f/2.8 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (4.77, 0.1, 4.13, 0.711714),
    2: (1.78, 2.61, 3.49, 0.710075),
    3: (0.22, 8.22, 0.56, 0.672186),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.2, 0.00355109, 0.000256305, -2.33716e-05, 2.0783e-06),
    6: (-0.728, 0.000703429, -1.42131e-05, 5.98131e-05, -1.12393e-05),
    12: (-3.851, 0.0017418, 8.82987e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (12.646, 0.6, 1.6935),  # 1
        (3.067, 1.08, None),
        (4.805, 0.75, 1.84666),
        (7.074, d4, None),
        (0.0, 0.1, None),  # 5
        (3.743, 0.8, 1.6779),
        (-15.671, 0.89, None),
        (-5.791, 0.6, 1.76182),
        (4.399, 0.39, None),
        (14.092, 0.96, 1.7859),  # 10
        (-4.706, d11, None),
        (5.551, 0.8, 1.788),
        (6.983, d13, None),
        (0.0, 0.5, 1.51633),
        (0.0, d15, None),  # 15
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
