"""Zoom lens, 10 elements, 6.69 to 50.5 mm, f/1.4 to 2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d22
    1: (1.0, 13.486, 2.2, 1.0, 0.100054),
    2: (9.366, 7.604, 7.086, 1.996, 0.099908),
    3: (13.745, 1.0, 14.686, 1.0, 0.099093),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00014419, -8.3553e-07, 7.2844e-10),
    17: (0.0, -0.00023971, -8.3744e-07, -4.5542e-08),
}  # fmt: skip


def rows(d5, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (60.5085, 1.0, 1.78472),  # 1
        (22.1594, 5.7, 1.6223),
        (-56.4987, 0.15, None),
        (21.949, 3.3, 1.60311),
        (66.4458, d5, None),  # 5
        (-227.5863, 0.9, 1.713),
        (10.3888, 2.3, None),
        (-10.4469, 0.8, 1.713),
        (8.6473, 2.7, 1.84666),
        (50.5924, d10, None),  # 10
        (0.0, 1.5, None),
        (10.5146, 4.4, 1.713),
        (-39.3761, 0.2, None),
        (10.3692, 3.984, 1.713),
        (-54.1837, 0.9867, 1.78472),  # 15
        (5.3437, d16, None),
        (8.4466, 4.7, 1.48749),
        (-17.4389, d18, None),
        (0.0, 5.1, 1.54771),
        (0.0, 1.21, None),  # 20
        (0.0, 0.6, 1.48749),
        (0.0, d22, None),  # 22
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
