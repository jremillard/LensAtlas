"""Zoom lens, 10 elements, 7.88 to 22.46 mm, f/3.01 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d11, d18
    1: (0.5, 9.33, 1.67),
    2: (3.98, 4.77, 6.27),
    3: (7.58, 1.59, 12.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 8.13303e-06, 6.55446e-09, -1.38923e-10, 3.75804e-12),
    16: (0.0, 0.000963921, 2.4366e-05, 2.25877e-07, 8.50646e-08),
    21: (0.0, 7.84314e-06, -9.3864e-07, -1.06675e-07, 0.0),
    22: (0.0, 0.000344265, 5.38542e-07, -3.26559e-07, 3.91953e-09),
}  # fmt: skip


def rows(d4, d11, d18):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (84.172, 0.73, 1.99269),  # 1
        (30.653, 0.12, None),
        (30.098, 2.65, 1.87317),
        (-47.904, d4, None),
        (-51.643, 0.6, 1.883),  # 5
        (11.415, 1.87, None),
        (0.0, 14.34, None),
        (0.0, 0.5, None),
        (32.076, 0.6, 1.59849),
        (8.636, 1.13, 1.84666),  # 10
        (15.501, d11, None),
        (0.0, 0.1, None),
        (7.275, 7.35, 1.80451),
        (-11.933, 0.14, None),
        (-10.619, 0.6, 1.98547),  # 15
        (61.892, 3.13, None),
        (39.012, 3.1, 1.84666),
        (8.511, d18, None),
        (51.651, 0.7, 1.883),
        (25.0, 0.9, None),  # 20
        (14.872, 3.52, 1.53048),
        (-10.122, 1.65, None),
        (0.0, 0.8, 1.54426),
        (0.0, 0.1, None),
        (0.0, 0.8, 1.5168),  # 25
        (0.0, 0.6, None),  # 26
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
