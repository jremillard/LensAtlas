"""Zoom lens for reflex cameras, 10 elements, 29.62 to 81.49 mm, f/4.1 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d19, d20
    1: (34.28, 2.14, 8.62, 0.0, 43.1289),
    2: (10.47, 5.93, 4.83, 14.49, 43.13121),
    3: (1.13, 9.72, 1.04, 28.98, 43.13339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 1.416455e-05, 2.139864e-09, 9.652477e-10, -5.607167e-12),
}  # fmt: skip


def rows(d6, d11, d15, d19, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (43.437, 1.8, 1.6968),  # 1
        (21.458, 6.56, None),
        (229.741, 1.5, 1.72916),
        (30.449, 1.9, None),
        (25.886, 2.73, 1.84666),  # 5
        (37.968, d6, None),
        (24.231, 1.3, 1.80518),
        (14.955, 5.0, 1.55963),
        (-88.239, 0.15, None),
        (31.026, 2.0, 1.6968),  # 10
        (224.789, d11, None),
        (0.0, 1.75, None),
        (-33.283, 1.7, 1.84666),
        (-16.122, 1.1, 1.60562),
        (39.023, d15, None),  # 15
        (77.037, 1.3, 1.84666),
        (30.801, 1.6, None),
        (35.956, 4.0, 1.51633),
        (-39.173, d19, None),
        (0.0, d20, None),  # 20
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
