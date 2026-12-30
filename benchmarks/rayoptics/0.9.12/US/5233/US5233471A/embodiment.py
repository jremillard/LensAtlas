"""Zoom lens, 10 elements, 10 to 60 mm, f/2 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d3, d8, d13, d16, d18
    1: (2.16, 23.03, 10.39, 8.99, -0.04740874),
    2: (17.69, 7.5, 7.22, 12.16, -0.1582018),
    3: (24.76, 0.43, 10.55, 8.83, -0.2293074),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.76e-06, -1.02e-09, -1.07e-12, 2.26e-14),
    10: (0.0, -2.29e-06, -2.59e-07, 8.29e-10, 1.12e-10),
    11: (0.0, 5.44e-05, -1.97e-07, -2.15e-09, 1.64e-10),
    16: (0.0, 6.99e-05, -4.19e-08, -1.16e-09, 1.33e-11),
}  # fmt: skip


def rows(d3, d8, d13, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (27.99, 1.71, 1.805),  # 1
        (19.62, 6.86, 1.589),
        (-173.25, d3, None),
        (32.12, 1.14, 1.834),
        (10.67, 3.92, None),  # 5
        (-13.3, 1.14, 1.697),
        (14.34, 3.29, 1.847),
        (-112.88, d8, None),
        (0.0, 0.57, None),
        (16.53, 4.29, 1.589),  # 10
        (-26.78, 4.75, None),
        (-28.28, 1.14, 1.847),
        (100.0, d13, None),
        (18.66, 1.14, 1.785),
        (11.76, 5.71, 1.694),  # 15
        (-30.87, d16, None),
        (0.0, 8.29, 1.517),
        (0.0, d18, None),  # 18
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
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
