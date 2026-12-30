"""Zoom lens, 14 elements, 17.94 to 84.48 mm, f/2.94 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.9  # no value depends on it

POSITIONS = {  # d5, d13, d22, d25, d27
    1: (0.58, 16.03, 2.62, 11.61, 13.186011),
    2: (9.85, 6.07, 8.68, 5.39, 24.975448),
    3: (19.17, 1.28, 14.2, 2.39, 30.256829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.845178, -5.64142e-06, 7.45369e-08, -1.38336e-09, 1.23619e-11),
    14: (-0.101557, -7.76908e-07, -6.5427e-08, -1.9514e-10, 0.0),
    19: (0.664216, 5.15408e-05, 2.33791e-07, -9.76227e-10, 1.37768e-11),
    26: (0.0, -2.46987e-05, -5.66166e-09, 1.77393e-10, -5.99554e-13),
}  # fmt: skip


def rows(d5, d13, d22, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (84.913, 2.0, 1.94595),  # 1
        (51.982, 6.37, 1.6968),
        (254.162, 0.15, None),
        (35.333, 5.08, 1.6968),
        (129.758, d5, None),  # 5
        (67.698, 1.16, 1.883),
        (12.426, 5.75, None),
        (-30.195, 1.16, 1.883),
        (41.751, 0.14, None),
        (27.001, 3.17, 1.94595),  # 10
        (-60.641, 2.89, None),
        (-20.826, 0.93, 1.854),
        (-65.343, d13, None),
        (21.18, 3.89, 1.6968),
        (97.48, 0.12, None),  # 15
        (19.716, 7.15, 1.59282),
        (-49.409, 0.12, None),
        (84.086, 0.7, 1.84666),
        (16.576, 0.12, None),
        (16.15, 3.91, 1.48749),  # 20
        (-167.499, 1.16, None),
        (0.0, d22, None),
        (1436.281, 0.7, 1.6968),
        (17.737, 2.15, 1.84666),
        (23.319, d25, None),  # 25
        (19.197, 4.5, 1.48749),
        (68.425, d27, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
