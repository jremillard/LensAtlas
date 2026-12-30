"""Zoom lens, 6 elements, 4.4 to 13.2 mm, f/2.8 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d6, d7, d11, d13, d15
    1: (0.24, 4.46, 2.61, 0.25, 3.31, 0.730568),
    2: (2.31, 2.39, 1.19, 1.54, 3.45, 0.709481),
    3: (4.55, 0.15, 0.1, 3.28, 2.8, 0.705017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000166609, -2.7421e-06, -1.8573e-07, 0.0),
    3: (-12.939, -0.00139316, 9.75592e-05, -2.56373e-06, 0.0),
    8: (-0.005, -0.00306313, -0.000232293, -7.53412e-05, 3.30742e-06),
    11: (-1.189, 0.0128018, 0.00175616, -7.21525e-05, 0.0),
    12: (-4.764, 0.00380909, -0.000152897, 5.78542e-06, 0.0),
}  # fmt: skip


def rows(d2, d6, d7, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.725, 1.09, 1.497),  # 1
        (-16.531, d2, None),
        (-8.82, 0.6, 1.816),
        (4.699, 0.42, None),
        (5.723, 0.74, 1.84666),  # 5
        (13.62, d6, None),
        (0.0, d7, None),
        (3.02, 1.71, 1.72916),
        (-7.65, 0.1, None),
        (-55.896, 0.89, 1.84666),  # 10
        (3.002, d11, None),
        (5.067, 0.8, 1.84666),
        (12.083, d13, None),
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
