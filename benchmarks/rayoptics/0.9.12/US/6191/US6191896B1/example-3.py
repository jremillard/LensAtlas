"""Zoom lens, 7 elements, 4.4 to 11 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d17
    1: (5.98, 0.7, 2.8, 0.8, 2.437372),
    2: (2.25, 1.7, 1.8, 3.45, 2.422445),
    3: (0.8, 2.7, 0.8, 6.14, 2.333031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000569394, 3.49652e-05, -4.54411e-06, 1.18831e-07),
    15: (0.0, 0.00327203, 0.000135228, -2.19414e-05, 1.41772e-06),
}  # fmt: skip


def rows(d6, d11, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (49.456, 1.63, 1.846659),  # 1
        (-63.039, 0.2, None),
        (38.338, 1.0, 1.731271),
        (6.0, 1.78, None),
        (-24.948, 1.0, 1.66532),  # 5
        (8.68, d6, None),
        (16.559, 2.5, 1.487),
        (-7.743, 0.2, None),
        (4.507, 1.47, 1.487),
        (71.146, 0.7, None),  # 10
        (0.0, d11, None),
        (-10.16, 1.0, 1.731623),
        (13.142, d13, None),
        (5.24, 1.82, 1.583126),
        (-891.564, d15, None),  # 15
        (0.0, 3.0, 1.51633),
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
