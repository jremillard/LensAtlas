"""Zoom lens, 11 elements, 38.8 to 150.4 mm, f/4.6 to 11.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d22
    1: (1.35, 4.36, 14.4, 7.535511),
    2: (4.94, 4.41, 9.18, 22.442137),
    3: (13.07, 4.84, 2.09, 74.396957),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 1.09309e-05, 1.01988e-07, -8.56331e-10),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-21.121, 0.9, 1.84666),  # 1
        (-29.095, 0.12, None),
        (34.993, 2.6, 1.48749),
        (-34.993, d4, None),
        (-28.386, 1.0, 1.772499),  # 5
        (67.752, 0.89, None),
        (305.983, 1.7, 1.805181),
        (-25.451, 0.5, None),
        (0.0, d9, None),
        (-12.495, 0.8, 1.834),  # 10
        (-21.729, 1.96, None),
        (-48.167, 2.46, 1.48749),
        (-17.117, 0.18, None),
        (50.923, 0.9, 1.84666),
        (21.439, 3.8, 1.583126),  # 15
        (-22.089, d16, None),
        (-39.736, 2.8, 1.84666),
        (-19.114, 0.51, None),
        (-20.723, 1.3, 1.772499),
        (1078.462, 3.86, None),  # 20
        (-19.439, 1.45, 1.772499),
        (-112.388, d22, None),  # 22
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
