"""Zoom lens, 9 elements, 6.5 to 62.6 mm, f/2.8 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d15, d17
    1: (0.8, 29.6, 10.2, 3.4),
    2: (13.6, 8.9, 11.1, 9.4),
    3: (23.2, 1.5, 28.1, 6.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.519, -9.82e-05, -4.32e-07, 1.54e-08, -3.64e-10),
    16: (0.0, -0.000623, -2.49e-06, -5.58e-07, -1.52e-08),
    17: (0.0, -0.000663, 3.78e-06, -8.83e-07, 4.5e-09),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (24.41, 1.0, 1.90366),  # 1
        (16.58, 4.6, 1.58313),
        (-195.75, d3, None),
        (-75.95, 0.9, 1.883),
        (15.49, 2.7, None),  # 5
        (-17.31, 0.9, 1.883),
        (20.77, 0.7, None),
        (24.96, 2.4, 1.92286),
        (-39.4, d9, None),
        (0.0, 0.8, None),  # 10
        (15.77, 2.4, 1.6935),
        (-28.03, 0.3, None),
        (6.46, 2.8, 1.497),
        (19.27, 0.8, 1.78472),
        (5.47, d15, None),  # 15
        (40.61, 1.9, 1.6935),
        (-29.25, d17, None),
        (0.0, 0.9, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.6, None),  # 21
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
