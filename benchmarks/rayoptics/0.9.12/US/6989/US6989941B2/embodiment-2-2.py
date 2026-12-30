"""Zoom lens, 8 elements, 2.93 to 7.63 mm, f/1.03 to 1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d16, d18
    1: (11.26, 8.01, 1.0, 4.071268),
    2: (1.83, 0.7, 8.31, 4.070218),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (-0.0903717, -0.000278287, 0.0003042504, -8.593563e-05, 6.829582e-06, 2.018911e-06, -1.947234e-07, -2.039004e-08, -1.69177e-09),
    12: (0.0, -0.0004038494, 0.001130303, -0.0002087437, 3.527649e-05, 1.626573e-06, -5.958696e-07, -4.149633e-08, 3.779334e-09),
}  # fmt: skip


def rows(d7, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (33.317, 0.75, 1.834),  # 1
        (10.087, 0.855, None),
        (13.533, 0.7, 1.834),
        (6.363, 4.256, None),
        (-14.084, 1.064, 1.69895),  # 5
        (10.468, 2.842, 1.92286),
        (-58.89, d7, None),
        (0.0, d8, None),
        (10.23, 5.324, 1.48749),
        (-54.617, 0.1, None),  # 10
        (10.274, 3.124, 1.58913),
        (0.0, 0.793, None),
        (-276.785, 0.75, 1.92286),
        (11.659, 0.682, None),
        (19.082, 3.802, 1.58913),  # 15
        (-11.255, d16, None),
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
