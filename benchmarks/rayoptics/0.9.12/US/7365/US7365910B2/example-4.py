"""Zoom lens, 8 elements, 4.65117 to 13.29161 mm, f/2.5 to 4.8337. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.23  # no value depends on it

POSITIONS = {  # d9, d16, d18
    1: (13.35295, 1.22323, 0.94992),
    2: (7.17214, 4.89168, 3.89804),
    3: (2.0, 2.01917, 12.56077),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (1.9221, 0.00010674, 7.5509e-07, -6.9692e-08),
    11: (0.0, -0.00014582, 4.2034e-08, 1.1204e-08),
    19: (0.0, -0.0018514, 6.5803e-06, -9.0686e-07),
}  # fmt: skip


def rows(d9, d16, d18):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (29.0184, 0.7437, 1.804),  # 1
        (7.3275, 1.3049, None),
        (0.0, 4.0, 1.804),
        (0.0, 3.5133, 1.804),
        (0.0, 0.3, None),  # 5
        (-31.2038, 0.7673, 1.804),
        (15.2085, 1.576, None),
        (33.1818, 1.5628, 1.84666),
        (-29.4113, d9, None),
        (0.0, 0.5, None),  # 10
        (20.3172, 1.9876, 1.58913),
        (-14.3558, 0.1387, None),
        (7.0863, 2.5021, 1.48749),
        (-521.1337, 0.0001, None),
        (217.6721, 5.9501, 1.84666),  # 15
        (4.534, d16, None),
        (10.1062, 1.8686, 1.603),
        (46.594, d18, None),
        (-22.5387, 2.3721, 1.58913),
        (-5.8538, 0.4297, None),  # 20
        (0.0, 0.8, 1.51633),
        (0.0, 0.8, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.3824, None),  # 25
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
print(json.dumps(out))
