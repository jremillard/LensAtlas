"""Zoom lens, 6 elements, 3.4 to 19.3 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13, d15
    1: (0.8, 6.888, 1.568, 1.163, 1.918375),
    2: (4.984, 2.285, 2.341, 2.91, 1.916154),
    3: (10.083, 0.9, 1.3, 2.335, 1.917708),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.0024004, -0.0011554, 0.00083042, 6.2446e-05, -2.0248e-05),
    8: (0.0, -0.0030186, -0.00071783, 0.00057385, 0.00011743, -2.4479e-05),
    12: (0.0, -0.041599, -0.0040957, -0.00028086, 2.6307e-05, -0.00010389),
    13: (0.0, -0.032188, 0.00012557, 0.0013471, -1.7388e-05, -2.5972e-05),
}  # fmt: skip


def rows(d4, d8, d9, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (10.632, 0.55, 1.8335),  # 1
        (7.201, 0.892, None),
        (7.857, 1.937, 1.7725),
        (77.655, d4, None),
        (153.589, 0.6, 1.7725),  # 5
        (2.19, 1.147, None),
        (7.51, 0.916, 1.8335),
        (18.393, d8, None),
        (0.0, d9, None),
        (2.353, 1.73, 1.48749),  # 10
        (-10.915, 0.673, None),
        (15.29, 0.615, 1.8335),
        (4.896, d13, None),
        (0.0, 4.2, 1.5168),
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
