"""Zoom lens, 2 elements, 39.3 to 68.2 mm, f/5.6 to 9.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (21.823, 12.862141),
    2: (9.798, 37.132333),
    3: (0.665, 69.080606),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5327, -0.00014421, -8.6138e-07, -5.8631e-08, 6.4932e-10, 6.388e-12),
    2: (0.5844, 3.9006e-05, -4.0428e-07, -2.9743e-09, 1.2607e-11, 1.9167e-12),
    3: (2.0079, 3.5939e-05, -4.0172e-07, 3.1202e-09, -4.4959e-11, 1.5913e-13),
    4: (5.9001, 1.601e-05, 2.0689e-07, -3.478e-09, 1.1114e-11, -9.1437e-15),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 4: radius (0 is flat), thickness, index."""
    return [
        (-40.791, 8.431, 1.4914),  # 1
        (-12.062, d2, None),
        (-40.28, 3.329, 1.584),
        (364.86, d4, None),  # 4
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
