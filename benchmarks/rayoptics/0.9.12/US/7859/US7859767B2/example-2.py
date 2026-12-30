"""Zoom lens, 18 elements, 35.07 to 69.54 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d23, d26, d31
    1: (6.42, 20.65, 2.0, 3.65, 9.44, 37.998204),
    2: (26.11, 9.45, 4.45, 3.65, 6.99, 41.590167),
    3: (42.66, 2.88, 5.4, 3.65, 6.04, 46.390755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.01143e-06, 2.1033e-09, -5.60268e-12, 1.20587e-14),
    18: (0.0, -5.67052e-06, -6.41421e-09, -2.40698e-12, -6.70496e-15),
    27: (0.0, -4.96342e-06, 7.47689e-09, -4.0246e-11, 9.54123e-14),
}  # fmt: skip


def rows(d5, d14, d20, d23, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (438.34026, 3.04, 1.84666),  # 1
        (129.36146, 7.11, 1.60311),
        (5118.03005, 0.24, None),
        (63.29385, 7.29, 1.713),
        (121.60118, d5, None),  # 5
        (101.39759, 2.0, 1.804),
        (20.34457, 8.49, None),
        (-73.11765, 1.6, 1.83481),
        (63.24341, 0.24, None),
        (40.44074, 7.63, 1.834),  # 10
        (-45.98531, 2.38, None),
        (-28.91585, 1.44, 1.804),
        (303.21782, 3.35, 1.80518),
        (-79.18958, d14, None),
        (46.68149, 5.44, 1.60311),  # 15
        (-81.11188, 1.5, None),
        (0.0, 2.0, None),
        (57.36112, 7.89, 1.58913),
        (-29.10794, 2.1, 1.84666),
        (-49.22506, d20, None),  # 20
        (-82.59598, 1.91, 1.804),
        (-44.56176, 1.28, 1.65412),
        (37.00583, d23, None),
        (-31.88183, 1.92, 1.48749),
        (-71.9258, 2.49, 1.84666),  # 25
        (-42.18896, d26, None),
        (190.4402, 5.89, 1.497),
        (-32.64803, 0.25, None),
        (55.16783, 7.53, 1.497),
        (-32.73903, 2.0, 1.65412),  # 30
        (56.7952, d31, None),  # 31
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
