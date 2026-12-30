"""Zoom lens, 16 elements, 7.4 to 49.5 mm, f/2.22 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d14, d24, d28, d32
    1: (1.0, 23.018, 1.0, 1.399, 2.009215),
    2: (20.9, 5.87, 4.206, 3.217, 2.007808),
    3: (28.705, 1.0, 1.0, 16.734, 2.000135),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -5.5658e-05, -1.8456e-07, -6.0664e-09),
    20: (0.0, 0.00028248, 1.7454e-06, 3.2532e-08),
}  # fmt: skip


def rows(d5, d14, d24, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (63.356, 1.2, 1.7985),  # 1
        (49.435, 4.655, 1.4931),
        (579.022, 0.1, None),
        (35.101, 4.695, 1.4931),
        (120.463, d5, None),  # 5
        (70.488, 0.8, 1.78831),
        (8.526, 5.198, None),
        (-90.436, 0.8, 1.7545),
        (-785.404, 2.674, 1.84666),
        (-17.628, 0.515, None),  # 10
        (-14.87, 0.8, 1.48749),
        (45.809, 1.366, None),
        (-26.33, 1.344, 1.84666),
        (-30.311, d14, None),
        (0.0, 0.8, None),  # 15
        (11.633, 2.165, 1.8042),
        (78.024, 4.756, None),
        (-96.322, 1.561, 1.7545),
        (-14.086, 0.8, 1.84666),
        (20.484, 0.155, None),  # 20
        (10.937, 2.506, 1.48749),
        (-29.274, 2.186, None),
        (90.101, 1.374, 1.7985),
        (-61.263, d24, None),
        (29.977, 0.8, 1.85),  # 25
        (10.683, 3.356, None),
        (11.252, 1.235, 1.7985),
        (13.786, d28, None),
        (22.159, 1.546, 1.7985),
        (89.583, 1.176, None),  # 30
        (0.0, 3.0, 1.5168),
        (0.0, d32, None),  # 32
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
