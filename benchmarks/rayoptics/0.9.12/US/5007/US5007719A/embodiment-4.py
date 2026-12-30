"""Zoom lens, 8 elements, 18.454 to 28.84 mm, f/3.45 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d15, d22
    1: (0.654, 9.191, 13.051),
    2: (6.24, 1.056, 15.598),
}

ASPHERES = {  # surface: K, A4
    8: (0.0, 7.8326e-06),
    22: (0.0, -3.5872e-05),
}  # fmt: skip


def rows(d7, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, None),  # 1
        (0.0, 1.0, 1.51633),
        (0.0, 3.5, None),
        (0.0, 1.0, 1.51633),
        (0.0, 0.5, None),  # 5
        (0.0, 1.0, 1.79952),
        (0.0, d7, None),
        (9.4521, 2.021, 1.51633),
        (-12.4347, 1.3127, 1.54869),
        (54.7151, 0.5, None),  # 10
        (0.0, 3.5, 1.54869),
        (0.0, 1.0, None),
        (-18.22, 0.8597, 1.6968),
        (6.3742, 1.2921, 1.883),
        (9.3375, d15, None),  # 15
        (0.0, 2.827, 1.72916),
        (-21.9151, 0.2, None),
        (32.5576, 2.5, 1.72916),
        (-86.3844, 0.2, None),
        (12.4283, 2.9503, 1.72916),  # 20
        (-65.1394, 0.97, 1.84666),
        (18.0705, d22, None),  # 22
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
