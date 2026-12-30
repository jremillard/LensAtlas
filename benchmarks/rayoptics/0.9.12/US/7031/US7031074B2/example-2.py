"""Zoom lens, 12 elements, 5.8 to 17.3 mm, f/2.89 to 4.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d11, d19, d23
    1: (1.2, 14.94, 7.68, 2.0, 1.151258),
    2: (8.17, 7.97, 1.71, 8.01, 1.066282),
    3: (15.14, 1.0, 1.0, 6.61, 3.218658),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000110558, -1.0197e-06, 7.9349e-09, -3.49749e-11),
    12: (0.0, -7.70888e-05, 2.55732e-07, -7.9445e-10, -6.13339e-11),
    20: (0.0, -1.76923e-05, 3.83822e-07, -8.16788e-09, 1.40087e-10),
}  # fmt: skip


def rows(d5, d10, d11, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (120.0, 1.4, 1.84666),  # 1
        (47.947, 4.0, 1.7725),
        (777.8, 0.1, None),
        (38.0, 3.13, 1.744),
        (157.162, d5, None),  # 5
        (-107.942, 1.0, 1.7495),
        (7.565, 4.95, None),
        (-11.99, 1.4, 1.48749),
        (13.998, 4.38, 1.7495),
        (-25.914, d10, None),  # 10
        (0.0, d11, None),
        (10.269, 3.34, 1.7495),
        (-85.882, 0.1, None),
        (22.337, 0.8, 1.69895),
        (8.1, 5.64, 1.5168),  # 15
        (-7.056, 0.8, 1.7552),
        (9.105, 0.71, None),
        (22.991, 2.35, 1.62041),
        (-22.34, d19, None),
        (17.024, 2.53, 1.744),  # 20
        (-58.471, 3.16, None),
        (0.0, 3.26, 1.5168),
        (0.0, d23, None),  # 23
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
