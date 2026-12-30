"""Zoom lens, 12 elements, 5.7 to 54.95 mm, f/2.88 to 3.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d12, d13, d20, d23, d25
    1: (0.8, 22.89, 4.4, 5.88, 2.2, 7.347931),
    2: (18.27, 6.45, 0.868, 4.88, 6.75, 7.340537),
    3: (23.57, 1.82, 1.399, 8.84, 2.25, 7.344538),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (0.00418198, -2.368e-05, -8.1624e-05, -3.62525e-05, 9.59434e-06, -1.27944e-06, 5.64188e-08, 0.0, -7.69897e-10),
}  # fmt: skip


def rows(d5, d12, d13, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (57.362, 1.2, 1.84666),  # 1
        (28.923, 4.1, 1.48749),
        (-161.49, 0.2, None),
        (25.004, 2.8, 1.772499),
        (73.138, d5, None),  # 5
        (44.14, 0.7, 1.834),
        (6.64, 3.13, None),
        (-18.987, 0.6, 1.806098),
        (32.22, 0.66, None),
        (16.269, 2.5, 1.84666),  # 10
        (-22.26, 0.6, 1.772499),
        (346.847, d12, None),
        (0.0, d13, None),
        (9.187, 2.6, 1.583126),
        (-421.284, 2.16, None),  # 15
        (17.477, 0.6, 1.761821),
        (8.326, 0.82, None),
        (63.679, 1.4, 1.48749),
        (-32.982, 1.11, None),
        (0.0, d20, None),  # 20
        (16.607, 2.6, 1.696797),
        (-16.607, 0.6, 1.84666),
        (-82.933, d23, None),
        (0.0, 2.2, 1.51633),
        (0.0, d25, None),  # 25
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
