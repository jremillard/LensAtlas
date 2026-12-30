"""Zoom lens, 8 elements, 9.03 to 49.99 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19
    1: (0.2, 0.8, 44.526, 10.47463),
    2: (25.682, 12.199, 7.645, 10.45538),
    3: (40.757, 0.8, 3.969, 10.41334),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0798, -1.8381e-05, -5.4335e-07, 2.7831e-09),
    13: (3.3655, -7.74e-07, -5.013e-07, -6.9081e-10),
    17: (-1.4297, 4.8521e-05, -2.6079e-06, 7.7605e-08),
}  # fmt: skip


def rows(d4, d8, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (49.3751, 1.9, 1.80518),  # 1
        (32.061, 1.3558, None),
        (33.9112, 10.0, 1.6968),
        (-1341.8259, d4, None),
        (238.1045, 1.53, 1.48749),  # 5
        (15.3165, 6.12, None),
        (-33.9198, 1.53, 1.48749),
        (47.4871, d8, None),
        (57.8704, 2.68, 1.84666),
        (165.2504, d10, None),  # 10
        (0.0, 0.5344, None),
        (15.5559, 5.3688, 1.713),
        (-59.5659, 4.1627, None),
        (-14.6363, 1.5, 1.69895),
        (12.3428, 0.3931, None),  # 15
        (13.2176, 5.0166, 1.6968),
        (-12.7471, 1.0, None),
        (0.0, 5.3, 1.51633),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
