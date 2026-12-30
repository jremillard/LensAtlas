"""Zoom lens, 18 elements, 18.5 to 131 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d19, d22, d30
    1: (2.1, 20.57, 2.8, 10.04, 38.000077),
    2: (27.3, 9.5, 8.82, 4.01, 52.816594),
    3: (48.28, 2.5, 11.84, 1.0, 69.752598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.8486e-05, -5.977e-08, 1.6277e-10, -1.7269e-13),
    28: (0.0, 1.5159e-05, 2.6157e-08, -1.22e-10, 4.4211e-13),
}  # fmt: skip


def rows(d5, d14, d19, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (165.424, 2.0, 1.834),  # 1
        (48.8442, 9.0, 1.49782),
        (-1123.3428, 0.1, None),
        (52.8883, 6.3, 1.6968),
        (565.8602, d5, None),  # 5
        (131.9698, 0.15, 1.55389),
        (87.9798, 1.2, 1.804),
        (13.1453, 5.98, None),
        (-36.5788, 1.0, 1.804),
        (42.0417, 0.1, None),  # 10
        (29.0952, 4.8, 1.84666),
        (-37.4707, 1.05, None),
        (-21.5887, 1.0, 1.788),
        (-63.6197, d14, None),
        (50.6723, 3.0, 1.62041),  # 15
        (-31.8329, 0.1, None),
        (26.8756, 3.6, 1.48749),
        (-28.9435, 1.0, 1.84666),
        (-1168.8001, d19, None),
        (-30.7314, 1.0, 1.788),  # 20
        (21.6618, 2.2, 1.80518),
        (226.2542, d22, None),
        (103.7168, 5.0, 1.49782),
        (-21.6146, 0.1, None),
        (50.7363, 5.3, 1.49782),  # 25
        (-22.7721, 0.8, 1.7725),
        (-39.4137, 0.05, 1.55389),
        (-37.5331, 1.0, None),
        (-42.2349, 1.4, 1.801),
        (-1000.0, d30, None),  # 30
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
