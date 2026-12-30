"""Zoom lens, 4 elements, 23.2 to 43.8 mm, f/5.5 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9
    1: (9.312, 5.412517),
    2: (4.754, 16.770452),
    3: (2.564, 27.074802),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.6776e-06, 6.9725e-06, 5.081e-08, -2.0813e-09, -3.3754e-11, 0.0),
    2: (0.0, 0.00024136, 6.4669e-06, 4.2869e-07, -1.8713e-08, 3.7974e-10, 0.0),
    6: (0.0, 7.7958e-05, 2.2118e-06, 3.9015e-07, -2.6261e-08, 5.6827e-10, -4.2225e-12),
    7: (0.0, 4.8729e-07, 3.0491e-06, 1.2081e-07, -7.6666e-09, 1.1044e-10, -4.7104e-13),
}  # fmt: skip


def rows(d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-14.8, 1.7, 1.84506),  # 1
        (-20.252, 3.312, None),
        (69.919, 2.755, 1.48749),
        (-8.738, 0.8, None),
        (0.0, d5, None),  # 5
        (-29.042, 2.5, 1.62017),
        (-18.275, 3.584, None),
        (-8.924, 0.8, 1.72342),
        (-58.279, d9, None),  # 9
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
