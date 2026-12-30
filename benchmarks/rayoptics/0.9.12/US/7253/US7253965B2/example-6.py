"""Zoom lens, 18 elements, 18.2 to 195 mm, f/3.39 to 5.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.91  # no value depends on it

POSITIONS = {  # d5, d14, d25, d32
    1: (2.3, 26.62125, 9.01461, 39.00005),
    2: (33.71167, 9.94876, 2.72428, 72.046754),
    3: (56.78494, 2.0, 1.0, 85.151452),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (98.0, 1.8339e-05, -5.6439e-08, 1.4755e-10, -8.785e-14),
    26: (7.5914, -2.7125e-05, -3.5738e-08, -1.103e-09, 0.0),
    27: (-21.6352, 5.9566e-06, 2.1454e-08, -9.0928e-10, 1.4227e-13),
}  # fmt: skip


def rows(d5, d14, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (141.0864, 2.0, 1.85026),  # 1
        (58.5781, 9.1, 1.49782),
        (-703.5686, 0.1, None),
        (57.7535, 6.5, 1.696797),
        (295.6638, d5, None),  # 5
        (300.3003, 0.2, 1.55389),
        (123.171, 1.2, 1.816),
        (15.1313, 7.0493, None),
        (-28.6448, 1.0, 1.816),
        (50.7903, 0.2, None),  # 10
        (40.1093, 5.0, 1.84666),
        (-28.3281, 1.0911, None),
        (-20.5154, 1.0, 1.816),
        (-61.0747, d14, None),
        (0.0, 0.5, None),  # 15
        (30.3522, 3.5114, 1.518229),
        (-35.5964, 0.2, None),
        (29.5783, 4.0343, 1.49782),
        (-24.0429, 1.2, 1.85026),
        (1141.3935, 1.7299, None),  # 20
        (-178.6037, 1.0, 1.816),
        (1221.177, 1.1998, None),
        (-40.931, 2.9628, 1.800999),
        (-15.1852, 1.0, 1.693501),
        (1194.9388, d25, None),  # 25
        (45.8535, 4.0, 1.583129),
        (-56.889, 0.2, None),
        (1028.4928, 4.7, 1.49782),
        (-23.1426, 0.2023, None),
        (-108.2949, 1.2, 1.834807),  # 30
        (21.8681, 3.1831, 1.516798),
        (299.866, d32, None),  # 32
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
