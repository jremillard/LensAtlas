"""Zoom lens, 8 elements, 36.499 to 101.998 mm, f/2.86 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16
    1: (28.163, 7.13908),
    2: (11.049, 17.39441),
    3: (0.8, 34.55877),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.848904, -1.18325e-05, -2.24362e-07, 1.0183e-09, -1.61258e-11),
    15: (-0.740928, -1.15571e-05, 1.32849e-08, -1.08431e-10, 3.91805e-13),
}  # fmt: skip


def rows(d4, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-96.368, 0.8, 1.883),  # 1
        (29.333, 1.143, None),
        (31.271, 4.29, 1.80518),
        (215.479, d4, None),
        (17.287, 7.163, 1.497),  # 5
        (-49.128, 0.8, 1.7552),
        (-89.972, 3.383, None),
        (0.0, 0.8, None),
        (26.13, 5.426, 1.49831),
        (-22.379, 0.8, 1.883),  # 10
        (85.054, 5.583, None),
        (0.0, 14.0, None),
        (55.578, 2.742, 1.76182),
        (-1035.661, 7.107, None),
        (-12.689, 0.8, 1.497),  # 15
        (-94.418, d16, None),  # 16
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
