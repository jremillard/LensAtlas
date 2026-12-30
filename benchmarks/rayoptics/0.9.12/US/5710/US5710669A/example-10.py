"""Zoom lens, 15 elements, 17.5 to 34.08 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.88  # no value depends on it

POSITIONS = {  # d6, d11, d18, d27, d28
    1: (18.82, 0.84, 7.63, 0.0, 40.060328),
    2: (5.15, 5.69, 2.77, 10.51, 40.071945),
    3: (1.1, 8.46, 0.0, 17.66, 40.096815),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 8.292e-06, -2.909e-09, 6.879e-12, -4.299e-15, 8.092e-18, 0.0),
    27: (0.0, 1.019e-05, 1.828e-08, -1.763e-10, 2.251e-12, -1.051e-14, 1.909e-17),
}  # fmt: skip


def rows(d6, d11, d18, d27, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (58.95, 2.0, 1.7725),  # 1
        (18.64, 15.13, None),
        (-58.99, 1.2, 1.83481),
        (84.59, 2.0, None),
        (109.08, 3.1, 1.80518),  # 5
        (-155.22, d6, None),
        (101.19, 1.0, 1.85026),
        (26.6, 4.55, 1.48749),
        (-80.2, 0.15, None),
        (35.15, 4.35, 1.744),  # 10
        (-80.26, d11, None),
        (0.0, 2.31, None),
        (-89.55, 1.2, 1.883),
        (141.71, 2.07, None),
        (-35.02, 1.09, 1.6968),  # 15
        (30.49, 4.0, 1.84666),
        (-157.74, 1.5, None),
        (0.0, d18, None),
        (29.15, 4.69, 1.48749),
        (361.38, 4.75, 1.72916),  # 20
        (-29.41, 1.2, 1.84666),
        (-86.75, 0.2, None),
        (43.48, 1.3, 1.84666),
        (25.52, 1.38, None),
        (37.67, 6.92, 1.497),  # 25
        (-37.4, 1.6, 1.81474),
        (-51.716, d27, None),
        (0.0, d28, None),  # 28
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
