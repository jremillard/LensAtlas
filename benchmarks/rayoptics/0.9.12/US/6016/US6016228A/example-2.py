"""Zoom lens, 8 elements, 8.9 to 26.7 mm, f/2 to 2.877. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d15, d17, d22
    1: (1.0, 21.458, 14.257, 7.48, 7.577, 2.000113),
    2: (11.686, 10.772, 7.512, 10.686, 11.116, 1.999647),
    3: (20.458, 2.0, 2.0, 9.897, 17.417, 1.999851),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.1011e-06, -4.1613e-09, 1.1957e-11, -1.5633e-14),
    6: (0.0, -4.6385e-05, -5.6702e-08, 2.8259e-09, -2.5546e-11),
    10: (0.0, -3.2121e-05, 5.1978e-10, -2.2641e-10, 8.2732e-13),
    16: (0.0, -3.1628e-05, 1.5533e-08, 1.6602e-10, -3.2434e-12),
}  # fmt: skip


def rows(d2, d8, d9, d15, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (51.1602, 6.0, 1.49241),  # 1
        (-340.7162, d2, None),
        (105.0895, 2.0, 1.49241),
        (10.4665, 7.7608, None),
        (-29.9386, 1.505, 1.49241),  # 5
        (33.9326, 2.8972, None),
        (43.1092, 2.5, 1.84666),
        (184.303, d8, None),
        (0.0, d9, None),
        (24.1821, 4.7604, 1.49241),  # 10
        (-30.7507, 0.15, None),
        (10.1953, 4.6184, 1.56883),
        (26.5327, 0.17, None),
        (32.2596, 1.1311, 1.84666),
        (8.6992, d15, None),  # 15
        (18.2256, 4.5, 1.49241),
        (-27.7589, d17, None),
        (0.0, 1.6, 1.5242),
        (0.0, 2.63, 1.54425),
        (0.0, 1.0, None),  # 20
        (0.0, 1.0, 1.5),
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
