"""Zoom lens, 7 elements, 37.9 to 6.7 mm, f/2.12 to 1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16
    1: (20.447, 1.65, 5.7, 3.75, 3.109723),
    2: (12.019, 10.079, 2.326, 7.124, 3.109025),
    3: (1.0, 21.097, 4.35, 5.1, 3.108591),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.00022439, -6.0006e-06, 1.8651e-07, -4.9533e-09, -7.5636e-11),
    11: (0.0, 6.6791e-05, -1.5127e-07, -9.0123e-09, -3.2857e-11, 7.4825e-12),
    14: (0.0, 0.00012629, 1.5663e-06, -1.0829e-07, 1.4388e-08, -4.3303e-10),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (20.686, 1.3, 1.8335),  # 1
        (14.876, 1.0, None),
        (16.091, 4.3, 1.6968),
        (474.048, d4, None),
        (-72.446, 1.0, 1.7545),  # 5
        (6.378, 2.25, None),
        (19.313, 1.925, 1.84666),
        (41.725, d8, None),
        (0.0, d9, None),
        (12.566, 3.2, 1.7725),  # 10
        (162.397, 4.2, None),
        (33.502, 1.3, 1.8335),
        (8.652, 3.2, 1.7725),
        (-67.775, d14, None),
        (0.0, 5.5, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
