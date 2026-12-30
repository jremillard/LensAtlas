"""Zoom lens, 10 elements, 5.15 to 60 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d19, d23
    1: (0.8, 23.73, 6.14, 3.98, 2.37, 1.262725),
    2: (13.142, 11.388, 1.5, 5.625, 5.365, 1.28072),
    3: (23.03, 1.5, 1.5, 9.78, 1.21, 1.269412),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -9.0419e-05, -3.3074e-07, -1.7322e-08, 5.7903e-11),
    12: (0.0, -0.00012676, 7.3007e-07, -6.8593e-08, 8.6365e-10),
}  # fmt: skip


def rows(d5, d10, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (36.09, 1.5, 1.84666),  # 1
        (23.626, 5.49, 1.60311),
        (409.879, 0.15, None),
        (27.826, 2.62, 1.60311),
        (73.08, d5, None),  # 5
        (73.08, 1.0, 1.6968),
        (6.607, 4.93, None),
        (-24.055, 0.8, 1.48749),
        (13.156, 2.55, 1.80518),
        (45.9518, d10, None),  # 10
        (0.0, d11, None),
        (14.4743, 2.92, 1.66524),
        (74.64, 0.15, None),
        (8.881, 3.61, 1.60311),
        (-82.161, 0.17, None),  # 15
        (16.439, 0.8, 1.84666),
        (5.739, d17, None),
        (11.59, 2.43, 1.6968),
        (272.114, d19, None),
        (0.0, 6.0, 1.54771),  # 20
        (0.0, 1.21, None),
        (0.0, 0.75, 1.48749),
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
