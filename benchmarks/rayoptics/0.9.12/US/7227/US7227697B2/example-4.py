"""Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d5, d7, d11
    1: (4.67, 0.32, 0.8, 0.55509),
    2: (2.29, 0.44, 3.07, 0.428552),
    3: (0.22, 0.92, 4.66, 0.437143),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00569641, 0.000235992, -2.52963e-05),
    2: (0.0, 0.00209681, 0.000885379, 4.65698e-05),
    4: (-1.264, -0.00299871, 0.000856382, -0.00245981),
    5: (0.0, 0.0232834, -0.00913667, 9.53145e-05),
    7: (-0.733, 0.00038736, 0.0227818, -0.00556995),
    9: (-2.574, -0.00523761, -0.000527217, 3.23103e-05),
}  # fmt: skip


def rows(d2, d5, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-6.033, 0.5, 1.52542),  # 1
        (6.342, d2, None),
        (0.0, -0.02, None),
        (2.148, 1.43, 1.52542),
        (-2.989, d5, None),  # 5
        (6.27, 0.5, 1.84666),
        (1.851, d7, None),
        (-8.613, 1.13, 1.52542),
        (-3.368, 2.52, None),
        (0.0, 0.5, 1.51633),  # 10
        (0.0, d11, None),  # 11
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
