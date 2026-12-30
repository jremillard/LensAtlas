"""Zoom lens, 4 elements, 5.5 to 22 mm, f/2.84 to 5.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d9
    1: (23.03, 9.02),
    2: (8.67, 13.72),
    3: (1.49, 23.11),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000690799, -1.17782e-05, 4.88182e-08),
    2: (0.0, -0.000406939, 4.52557e-05, -1.51312e-06),
    3: (0.0, -0.00103153, 2.22306e-05, -2.57487e-07),
    4: (0.0, -0.00055636, 4.49314e-06, 1.08906e-08),
    6: (0.0, -0.000580555, -3.39765e-06, -2.44132e-06),
    7: (0.0, 0.00225406, -0.000280904, 1.27498e-05),
    8: (0.0, 0.00285554, -0.000215203, 8.69324e-06),
    9: (0.0, 0.00348116, 3.63247e-06, 1.69137e-05),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-79.529, 1.2, 1.883),  # 1
        (6.338, 2.02, None),
        (9.087, 2.14, 1.84666),
        (25.643, d4, None),
        (0.0, 0.8, None),  # 5
        (4.591, 3.76, 1.497),
        (-19.255, 0.0, None),
        (13.328, 0.8, 1.84666),
        (6.34, d9, None),
        (0.0, 1.44, 1.54771),  # 10
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 13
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
