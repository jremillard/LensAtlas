"""Zoom lens, 11 elements, 1 to 19.99 mm, f/1.85 to 3.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d23
    1: (0.21, 6.0, 2.78, 0.73, 0.9052024),
    2: (4.9, 1.3, 1.13, 2.39, 0.8915763),
    3: (5.79, 0.41, 2.9, 0.61, 0.8711783),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (-2.50798, 0.0204055, -0.00287508, -0.000623936, 0.0010818, -0.000236535),
    16: (-8.84264, 0.00694108, -0.00362483, 0.00184163, -1.00394e-05, -9.76033e-05),
}  # fmt: skip


def rows(d5, d13, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (11.418, 0.32, 1.84666),  # 1
        (6.159, 1.28, 1.603112),
        (-54.401, 0.05, None),
        (5.371, 0.68, 1.639539),
        (13.218, d5, None),  # 5
        (11.86, 0.2, 1.834),
        (1.266, 0.58, None),
        (-4.968, 0.17, 1.804),
        (4.967, 0.15, None),
        (2.681, 0.59, 1.84666),  # 10
        (-5.821, 0.03, None),
        (-4.397, 0.17, 1.772499),
        (8.565, d13, None),
        (0.0, 0.24, None),
        (2.197, 0.88, 1.583126),  # 15
        (-6.237, 0.07, None),
        (3.23, 0.2, 1.805181),
        (1.899, d18, None),
        (3.521, 0.61, 1.51633),
        (-1.986, 0.17, 1.805181),  # 20
        (-3.697, d21, None),
        (0.0, 0.8, 1.51633),
        (0.0, d23, None),  # 23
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
