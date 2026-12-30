"""Zoom lens, 5 elements, 20.6 to 48.8 mm, f/5.82 to 8.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (8.676, 4.82922),
    2: (3.988, 16.612975),
    3: (0.9, 34.976837),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00034162, 5.6114e-05, -7.5287e-06, 6.5612e-07, -2.1864e-08, 0.0),
    2: (0.0, 0.00083236, 2.087e-05, -7.4283e-08, 1.3988e-07, -6.2795e-09, 0.0),
    8: (0.0, 0.00019503, -1.3875e-05, 1.2823e-06, -4.5437e-08, 7.3124e-10, -4.2684e-12),
    9: (0.0, 3.0932e-05, -6.9574e-06, 4.3539e-07, -7.4512e-09, -1.5843e-11, 9.8606e-13),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-16.284, 1.5, 1.84506),  # 1
        (-20.286, 1.3, None),
        (0.0, 1.3, None),
        (-9.843, 1.0, 1.80518),
        (-11.404, 0.1, None),  # 5
        (460.653, 2.6, 1.48749),
        (-7.196, d7, None),
        (-43.708, 2.781, 1.5251),
        (-19.589, 3.682, None),
        (-7.966, 0.8, 1.757),  # 10
        (-41.249, d11, None),  # 11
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
