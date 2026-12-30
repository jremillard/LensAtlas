"""Zoom lens, 10 elements, 1 to 12 mm, f/1.85 to 2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23
    1: (0.29, 5.43, 1.72, 0.822475),
    2: (4.29, 1.43, 0.42, 2.129532),
    3: (5.41, 0.31, 1.12, 1.424406),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.876, -0.0002094, -0.0001492, -0.0001901, 5.254e-05),
    21: (-4.791, -0.009757, -0.001743, -0.002056, -2.324e-05),
}  # fmt: skip


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (22.442, 0.52, 1.84666),  # 1
        (8.468, 1.53, None),
        (9.177, 1.79, 1.496999),
        (-84.293, 0.06, None),
        (11.858, 0.94, 1.603112),  # 5
        (103.797, 0.06, None),
        (6.779, 0.82, 1.772499),
        (15.808, d8, None),
        (24.112, 0.18, 1.882997),
        (1.877, 0.78, None),  # 10
        (-2.755, 0.18, 1.696797),
        (3.101, 0.27, None),
        (3.933, 0.45, 1.84666),
        (-27.38, d14, None),
        (0.0, 0.33, None),  # 15
        (3.248, 0.67, 1.583126),
        (-12.289, d17, None),
        (3.706, 0.21, 1.84666),
        (1.588, 0.04, None),
        (1.722, 0.94, 1.583126),  # 20
        (-4.481, 1.21, None),
        (0.0, 1.17, 1.51633),
        (0.0, d23, None),  # 23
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
