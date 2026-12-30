"""Zoom lens, 4 elements, 23.2 to 43.8 mm, f/5.74 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (9.136, 5.438256),
    2: (4.562, 16.833556),
    3: (2.364, 27.17207),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00010614, 8.0984e-06, 5.1777e-08, -2.0828e-09, -3.3776e-11, 0.0),
    2: (0.0, 0.00031615, 8.0354e-06, 4.35e-07, -1.8699e-08, 3.7975e-10, 0.0),
    6: (0.0, 7.1571e-05, -4.1851e-07, 4.0008e-07, -2.5565e-08, 5.705e-10, -4.2312e-12),
    7: (0.0, -5.0606e-06, 7.4298e-07, 1.585e-07, -8.4091e-09, 1.1539e-10, -3.4681e-13),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-14.97, 1.7, 1.84506),  # 1
        (-20.32, 3.577, None),
        (70.758, 3.283, 1.48749),
        (-8.812, 1.0, None),
        (0.0, d5, None),  # 5
        (-26.729, 2.5, 1.62017),
        (-17.038, 3.584, None),
        (-8.69, 0.8, 1.6942),
        (-65.045, d9, None),  # 9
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
