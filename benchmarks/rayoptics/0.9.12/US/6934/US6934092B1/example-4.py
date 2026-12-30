"""Zoom lens, 4 elements, 1 to 2.57 mm, f/2.85 to 4.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d7, d9, d11
    1: (4.2, 1.16, 0.51, 0.616964),
    2: (0.8, 0.39, 1.2, 0.61044),
    3: (0.44, 0.28, 1.39, 0.618095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.81994, 0.106357, -0.00327203, -0.00967866, 0.00257786),
    8: (-0.0707393, -0.0442876, -0.0975518, 0.588472, -1.46412),
    9: (43.0997, 0.29052, 0.279491, 2.3265, -5.61094),
}  # fmt: skip


def rows(d6, d7, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (2.676, 0.26, 1.696797),  # 1
        (1.51, 0.42, None),
        (2.624, 0.21, 1.693501),
        (1.148, 0.39, None),
        (1.666, 0.39, 1.698947),  # 5
        (3.315, d6, None),
        (0.0, d7, None),
        (0.9, 1.28, 1.496999),
        (3.814, d9, None),
        (0.0, 0.8, 1.51633),  # 10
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
