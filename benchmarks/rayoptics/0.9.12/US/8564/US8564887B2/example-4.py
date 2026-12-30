"""Zoom lens, 7 elements, 2.9 to 9.35 mm, f/1.25 to 2.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.14  # no value depends on it

POSITIONS = {  # d6, d7, d13, d15, d17
    1: (22.2, 7.92, 3.35, 2.9, 1.98745),
    2: (5.82, 4.56, 2.4, 7.21, 1.98876),
    3: (2.88, 1.2, 1.45, 11.52, 1.99511),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-1.30558, 5.27322e-05, 6.81035e-07, 4.31956e-09),
    9: (0.0, 0.000164904, 9.97833e-07, 7.65853e-09),
}  # fmt: skip


def rows(d6, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (22.28, 1.5, 1.883),  # 1
        (7.771, 6.65, None),
        (-19.993, 0.75, 1.6968),
        (23.208, 1.07, None),
        (21.875, 2.0, 1.94595),  # 5
        (93.076, d6, None),
        (0.0, d7, None),
        (11.444, 2.98, 1.6935),
        (192.462, 0.23, None),
        (12.87, 3.59, 1.497),  # 10
        (-24.092, 1.15, None),
        (18.402, 0.7, 1.92286),
        (6.589, d13, None),
        (10.85, 2.01, 1.6935),
        (-160.968, d15, None),  # 15
        (0.0, 2.0, 1.544),
        (0.0, d17, None),  # 17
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
