"""Zoom lens, 8 elements, 5.43 to 15.8 mm, f/2.7116 to 4.5293. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.27  # no value depends on it

POSITIONS = {  # d7, d10, d15, d17, d19
    1: (13.12435, 0.8188, 0.6, 1.4, 2.71758),
    2: (4.47821, 1.71785, 2.00387, 8.20925, 2.25155),
    3: (0.5, 0.5, 4.09707, 11.9374, 1.62627),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00021855, 3.4923e-07, 0.0, 0.0),
    9: (5.153, -0.0002434, -7.4872e-06, 2.0515e-07, -1.0188e-08),
    17: (-3.7152, 0.0012209, -1.7576e-05, 2.581e-06, -1.2193e-07),
    19: (1.4583, -0.00015578, -1.1072e-05, 5.6481e-07, -8.6742e-09),
}  # fmt: skip


def rows(d7, d10, d15, d17, d19):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (15.9959, 2.0, 1.84666),  # 1
        (17.9366, 0.8, None),
        (122.3665, 1.0, 1.72916),
        (6.15, 1.9, None),
        (0.0, 4.1, 1.56883),  # 5
        (0.0, 3.9, 1.56883),
        (0.0, d7, None),
        (0.0, 0.5928, None),
        (14.1418, 3.0, 1.8061),
        (-138.1914, d10, None),  # 10
        (9.2691, 3.2, 1.48749),
        (-18.4588, 1.0064, 1.84666),
        (7.4386, 0.5, None),
        (9.1725, 2.4, 1.80518),
        (-16.417, d15, None),  # 15
        (44.6119, 0.8, 1.84666),
        (8.9511, d17, None),
        (11.255, 2.6, 1.58913),
        (673.2282, d19, None),
        (0.0, 1.5, 1.51633),  # 20
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 24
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
