"""Zoom lens, 9 elements, 1 to 3 mm, f/2.8 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d19
    1: (2.86, 0.87, 0.81, 0.217106),
    2: (1.43, 1.98, 0.71, 0.207002),
    3: (0.41, 3.48, 1.0, 0.189799),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.161455, -0.162311, -0.179179, 0.0487115, -0.862775),
}  # fmt: skip


def rows(d8, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (5.629, 0.44, 1.772499),  # 1
        (-69.26, 0.04, None),
        (3.085, 0.15, 1.712995),
        (1.526, 0.62, None),
        (-3.76, 0.15, 1.785896),  # 5
        (1.563, 0.27, None),
        (1.855, 0.29, 1.84666),
        (4.519, d8, None),
        (0.0, 0.13, None),
        (0.835, 0.4, 1.583126),  # 10
        (2.191, 0.09, 1.761821),
        (0.909, 0.13, None),
        (6.364, 0.25, 1.712995),
        (-2.07, d14, None),
        (19.25, 0.3, 1.772499),  # 15
        (-2.573, 0.09, 1.84666),
        (-4.634, d17, None),
        (0.0, 0.55, 1.51633),
        (0.0, d19, None),  # 19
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
