"""Zoom lens, 13 elements, 5.88 to 56.58 mm, f/2.88 to 3.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d12, d21, d26
    1: (0.8, 26.18, 5.42, 7.320541),
    2: (19.21, 6.06, 4.45, 11.829956),
    3: (25.06, 1.92, 8.63, 7.11301),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (0.147049, -6.69157e-05, -3.16092e-05, -8.82016e-05, 3.00972e-05, -6.08389e-06, 5.94624e-07, 0.0, -4.75973e-09),
}  # fmt: skip


def rows(d6, d12, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (49.604, 1.2, 1.84666),  # 1
        (28.231, 3.9, 1.48749),
        (-289.121, 0.05, 1.538207),
        (-699.944, 0.2, None),
        (26.806, 2.7, 1.772499),  # 5
        (82.319, d6, None),
        (41.33, 0.7, 1.834),
        (6.915, 3.18, None),
        (-24.019, 0.6, 1.772499),
        (24.019, 0.75, None),  # 10
        (15.542, 1.8, 1.92286),
        (100.016, d12, None),
        (0.0, 1.4, None),
        (9.471, 2.6, 1.583126),
        (-67.835, 0.05, 1.569872),  # 15
        (-93.456, 2.11, None),
        (15.304, 0.6, 1.761821),
        (8.013, 0.82, None),
        (40.743, 1.4, 1.48749),
        (-110.416, 1.11, None),  # 20
        (0.0, d21, None),
        (18.672, 2.3, 1.696797),
        (-14.792, 0.6, 1.84666),
        (-47.673, 2.2, None),
        (0.0, 2.2, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
