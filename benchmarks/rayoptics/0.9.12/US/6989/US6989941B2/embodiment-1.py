"""Zoom lens, 8 elements, 2.95 to 7.95 mm, f/0.95 to 1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d16, d18
    1: (10.98, 8.04, 1.0, 4.063115),
    2: (1.9, 0.72, 8.32, 4.069846),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    9: (-0.2849876, 0.0004558098, -0.0007633337, 0.0001507031, -7.326967e-06, -1.490101e-06, -1.15213e-07, 6.071938e-08, -3.926108e-09),
    10: (1.1514689, 0.0005138096, -0.0003482968, 0.0001279468, 1.208003e-05, -8.305275e-06, 1.064241e-06, -3.932436e-08, -5.343759e-10),
}  # fmt: skip


def rows(d7, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (18.496, 0.8, 1.83481),  # 1
        (9.039, 0.509, None),
        (10.872, 0.7, 1.834),
        (5.868, 3.896, None),
        (-10.834, 1.692, 1.69895),  # 5
        (10.834, 2.465, 1.92286),
        (-57.771, d7, None),
        (0.0, d8, None),
        (8.792, 5.711, 1.497),
        (-19.614, 0.202, None),  # 10
        (23.005, 2.552, 1.51633),
        (-101.87, 0.1, None),
        (21.774, 0.8, 1.92286),
        (8.25, 1.089, None),
        (13.755, 3.267, 1.6968),  # 15
        (-24.188, d16, None),
        (0.0, 4.0, 1.51633),
        (0.0, d18, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
