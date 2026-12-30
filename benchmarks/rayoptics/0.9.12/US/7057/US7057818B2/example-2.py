"""Zoom lens, 12 elements, 5.88 to 56.67 mm, f/2.88 to 3.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d12, d20, d23, d25
    1: (0.8, 21.6, 7.4, 2.2, 7.105145),
    2: (16.15, 4.95, 5.79, 7.35, 7.106317),
    3: (21.29, 1.8, 10.8, 1.8, 7.096316),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    14: (0.0408964, -0.000134146, -4.72848e-05, -3.80822e-05, 8.26264e-06, -1.25032e-06, 7.28112e-08, 0.0, -1.61077e-09),
    15: (500.0, -3.35471e-05, -4.34217e-05, 2.73743e-05, -4.35126e-06, 1.79087e-08, -1.90457e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (52.476, 1.2, 1.84666),  # 1
        (26.273, 4.1, 1.48749),
        (-145.911, 0.2, None),
        (22.798, 2.8, 1.772499),
        (68.407, d5, None),  # 5
        (44.103, 0.7, 1.834),
        (6.123, 2.97, None),
        (-18.136, 0.6, 1.806098),
        (34.016, 0.66, None),
        (14.87, 2.5, 1.84666),  # 10
        (-14.834, 0.6, 1.806098),
        (85.171, d12, None),
        (0.0, 1.4, None),
        (9.542, 2.6, 1.583126),
        (-235.483, 2.16, None),  # 15
        (15.882, 0.6, 1.84666),
        (8.692, 0.82, None),
        (81.296, 1.4, 1.48749),
        (-27.905, 1.11, None),
        (0.0, d20, None),  # 20
        (17.184, 2.6, 1.696797),
        (-15.751, 0.6, 1.84666),
        (-61.091, d23, None),
        (0.0, 2.8, 1.51633),
        (0.0, d25, None),  # 25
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
