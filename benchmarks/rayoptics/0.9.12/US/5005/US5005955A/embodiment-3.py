"""Viewfinder, 5 elements, 11 to 20 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.55  # no value depends on it

POSITIONS = {  # d4, d8
    1: (9.9, 7.1166),
    2: (1.2594, 15.7087),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.3, 0.0001391, 1.74e-06, -2.301e-07, 7.127e-09, 0.0),
    8: (-0.45, -7.585e-05, 1.068e-05, -2.25e-06, 1.44e-07, -3.8e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (190.445, 1.3, 1.49108),  # 1
        (5.199, 2.5, None),
        (6.58, 2.2, 1.49108),
        (9.594, d4, None),
        (13.608, 3.5, 1.49108),  # 5
        (-13.439, 2.4, None),
        (-4.6, 2.0, 1.49108),
        (-4.634, d8, None),
        (0.0, 18.0, 1.49108),
        (-15.223, 2.0, None),  # 10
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
print(json.dumps(out))
