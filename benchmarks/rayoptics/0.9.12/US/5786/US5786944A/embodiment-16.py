"""Zoom lens for a compact camera, 9 elements, 82 to 234 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d18
    1: (11.762, 9.447, 31.105),
    2: (36.109, 5.015, 46.9083),
    3: (42.55, 1.0, 90.5001),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -6.5731e-05, -3.1441e-07, 4.9324e-09, -6.0268e-11, 2.7929e-13),
    13: (0.0, -0.00012079, 6.6521e-07, -7.8435e-09, 8.4146e-11, -4.4119e-13),
    16: (0.0, -0.00013246, 7.3791e-07, -9.4943e-09, 8.6587e-11, -4.4144e-13),
}  # fmt: skip


def rows(d5, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (40.564, 8.85, 1.67339),  # 1
        (421.058, 0.1, None),
        (34.256, 8.48, 1.48749),
        (-488.749, 1.3, 1.80518),
        (29.724, d5, None),  # 5
        (-38.801, 2.45, 1.77551),
        (42.307, 1.32, None),
        (0.0, 1.48, None),
        (-274.307, 5.25, 1.5168),
        (-16.525, 0.9, None),  # 10
        (48.36, 5.13, 1.48749),
        (-20.656, d12, None),
        (-820.647, 0.8, 1.834),
        (19.756, 2.55, None),
        (-55.324, 0.8, 1.85),  # 15
        (35.028, 0.23, None),
        (105.734, 2.93, 1.7985),
        (-24.386, d18, None),  # 18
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
