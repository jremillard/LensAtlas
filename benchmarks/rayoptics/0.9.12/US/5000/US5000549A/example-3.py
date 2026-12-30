"""Zoom lens, 9 elements, 37.59 to 77.61 mm, f/3.3 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d18
    1: (14.42, 10.35881),
    2: (8.37, 24.52413),
    3: (2.32, 53.76975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 3.237e-05, 3.067e-08, -1.222e-11, 6.164e-12),
    17: (0.0, 3.297e-05, 1.627e-07, -1.032e-09, 1.646e-11),
}  # fmt: skip


def rows(d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (12.78, 3.0, 1.5927),  # 1
        (13.46, 2.16, None),
        (-32.18, 1.2, 1.816),
        (43.18, 0.55, None),
        (-72.88, 0.7, 1.741),  # 5
        (50.87, 2.8, 1.69895),
        (-26.02, 1.19, None),
        (0.0, 1.0, None),
        (17.54, 3.8, 1.53375),
        (-16.39, 0.0, None),  # 10
        (-16.39, 1.7, 1.84666),
        (-209.52, 4.58, None),
        (55.67, 3.0, 1.6228),
        (-26.42, d14, None),
        (-59.77, 4.5, 1.80518),  # 15
        (-20.07, 2.73, None),
        (-13.31, 1.5, 1.83481),
        (2842.11, d18, None),  # 18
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
