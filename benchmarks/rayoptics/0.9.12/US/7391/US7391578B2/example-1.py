"""Zoom projection lens, 10 elements, 18.41 to 22.09 mm, f/2.61 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.92  # no value depends on it

POSITIONS = {  # d8, d17, d22
    1: (13.427, 21.72, 0.01756393),
    2: (10.656, 24.248, 0.01822763),
    3: (8.118, 27.029, 0.01907349),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-998.9996, 0.00010275, -3.4111e-07, 1.0817e-09, -2.0312e-12),
    4: (17.8901, 8.7572e-05, -3.4237e-07, 5.8772e-10, -2.2013e-12),
    11: (-9.2787, 4.4718e-05, 5.9094e-08, 2.5226e-10, -3.8522e-13),
    14: (43.7802, -8.1119e-06, -2.8538e-08, 9.7309e-11, -3.2634e-12),
    15: (0.0024, 4.3557e-07, -3.3543e-08, -2.4506e-10, -1.4521e-12),
}  # fmt: skip


def rows(d8, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (34.83, 2.5, 1.72916),  # 1
        (17.58, 6.3, None),
        (665.83, 2.5, 1.52542),
        (69.18, 3.2, None),
        (166.23, 1.8, 1.48749),  # 5
        (17.41, 7.1, None),
        (25.87, 3.9, 1.84666),
        (42.17, d8, None),
        (65.32, 2.0, 1.69895),
        (15.24, 6.8, 1.8061),  # 10
        (-138.75, 1.75, None),
        (-48.58, 3.0, 1.51742),
        (-22.84, 4.25, None),
        (130.51, 3.7, 1.58313),
        (-22.58, 0.2, None),  # 15
        (45.37, 1.3, 1.84666),
        (16.53, d17, None),
        (35.0, 20.0, 1.5168),
        (0.0, 0.5, None),
        (0.0, 3.0, 1.48749),  # 20
        (0.0, 0.483, None),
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
