"""Zoom lens, 10 elements, 36 to 77.4 mm, f/3.5 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (22.8, 5.66, 21.827929),
    2: (8.5, 2.16, 41.853874),
    3: (0.8, 3.08, 49.792456),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -6.91e-09, -1.673e-08, 3.808e-11),
    20: (0.0, 1.505e-05, 8.823e-08, -9.685e-11),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-243.21, 1.7, 1.6968),  # 1
        (19.9, 3.32, None),
        (23.23, 3.8, 1.72825),
        (53.57, d4, None),
        (32.31, 2.3, 1.6968),  # 5
        (1136.87, 0.15, None),
        (19.03, 2.0, 1.60311),
        (61.28, 0.15, None),
        (23.21, 2.5, 1.60311),
        (85.18, 0.5, None),  # 10
        (-150.19, 2.6, 1.74077),
        (13.84, 1.13, None),
        (60.26, 3.5, 1.66446),
        (-34.75, 1.2, None),
        (0.0, d15, None),  # 15
        (-123.24, 2.5, 1.5927),
        (-16.14, 1.61, None),
        (-13.41, 1.0, 1.883),
        (130.43, 0.78, None),
        (-51.31, 2.5, 1.5927),  # 20
        (-21.99, d21, None),  # 21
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
