"""Zoom lens, 10 elements, 1 to 12.05 mm, f/1.85 to 2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23
    1: (0.2, 5.14, 1.86, 0.808855),
    2: (3.97, 1.38, 0.52, 2.156814),
    3: (5.03, 0.31, 1.25, 1.427155),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-1.955, -3.125e-06, -0.0001433, -0.0002042, 5.773e-05),
    21: (-4.659, -0.009695, -0.00138, -0.002223, -0.000509),
}  # fmt: skip


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (21.017, 0.48, 1.84666),  # 1
        (8.436, 1.53, None),
        (9.106, 1.55, 1.496999),
        (-70.657, 0.06, None),
        (11.824, 0.89, 1.603112),  # 5
        (122.697, 0.06, None),
        (6.665, 0.74, 1.772499),
        (16.411, d8, None),
        (18.312, 0.18, 1.882997),
        (1.883, 0.76, None),  # 10
        (-2.716, 0.18, 1.696797),
        (3.207, 0.27, None),
        (4.059, 0.45, 1.84666),
        (-296.135, d14, None),
        (0.0, 0.33, None),  # 15
        (3.221, 0.67, 1.583126),
        (-12.42, d17, None),
        (3.574, 0.21, 1.84666),
        (1.589, 0.04, None),
        (1.73, 0.94, 1.583126),  # 20
        (-4.439, 1.21, None),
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
