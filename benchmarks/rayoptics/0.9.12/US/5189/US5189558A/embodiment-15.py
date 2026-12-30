"""Zoom lens, 10 elements, 6.7 to 50.44 mm, f/1.44 to 2.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d17, d19, d24
    1: (0.7, 18.161, 4.709, 2.718, 0.010127),
    2: (10.89, 7.971, 2.563, 4.864, 0.010411),
    3: (18.161, 0.7, 6.507, 0.92, 0.011242),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 1.8511e-05, -1.0252e-06, 1.3963e-08),
    18: (0.0, -0.00037628, 4.7003e-07, -2.4529e-08),
}  # fmt: skip


def rows(d5, d10, d17, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (55.1109, 1.3, 1.84666),  # 1
        (28.897, 4.8, 1.56873),
        (-92.8429, 0.15, None),
        (20.7944, 3.45, 1.60311),
        (51.724, d5, None),  # 5
        (100.5677, 0.9, 1.72),
        (9.0549, 3.2, None),
        (-11.5198, 0.8, 1.60311),
        (12.5374, 2.0, 1.84666),
        (73.5525, d10, None),  # 10
        (14.7025, 3.3, 1.6968),
        (-55.8822, 1.0, None),
        (0.0, 1.5, None),
        (9.4162, 2.6, 1.6968),
        (30.8448, 0.7, None),  # 15
        (-32.905, 0.8, 1.84666),
        (10.4169, d17, None),
        (10.1889, 3.6, 1.56873),
        (-14.9311, d19, None),
        (0.0, 1.0, 1.51633),  # 20
        (0.0, 5.86, 1.54771),
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),
        (0.0, d24, None),  # 24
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
