"""Zoom lens, 10 elements, 4.5 to 12.9 mm, f/2 to 3.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d15, d17, d19
    1: (1.5, 11.235, 2.612, 2.934, 0.7502327),
    2: (3.16, 4.91, 8.56, 1.651, 0.7499292),
    3: (1.5, 1.331, 14.167, 1.283, 0.7496631),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.0010145481, -7.2075706e-05, -1.9174089e-06, -4.6087898e-08),
    8: (0.0, 0.00070130028, 4.6972417e-05, 3.3943302e-06, 0.0),
    15: (0.0, 0.0014752106, 5.5770047e-05, -1.08453e-06, 4.4294001e-07),
    16: (0.0, -0.0018942226, 6.9566995e-05, -1.3206893e-05, 7.3140343e-07),
    17: (0.0, 0.00074167453, -1.6789975e-05, 1.40742e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (15.797, 0.8, 1.58913),  # 1
        (7.557, 2.7, None),
        (0.0, 8.009, 1.84666),
        (0.0, d4, None),
        (-26.368, 0.8, 1.48749),  # 5
        (4.708, 0.518, None),
        (5.361, 2.154, 1.85),
        (10.802, d8, None),
        (0.0, 0.65, None),
        (6.699, 4.0, 1.7545),  # 10
        (-9.744, 0.01, 1.514),
        (-9.744, 0.8, 1.7985),
        (67.53, 0.537, None),
        (28.497, 0.8, 1.5834),
        (18.947, d15, None),  # 15
        (-30.752, 4.2, 1.5251),
        (-5.241, d17, None),
        (0.0, 1.5, 1.5168),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
