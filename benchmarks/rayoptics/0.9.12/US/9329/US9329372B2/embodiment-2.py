"""Zoom lens, 18 elements, 16 to 45 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.8  # no value depends on it

POSITIONS = {  # d10, d17, d22
    1: (40.43, 2.46, 38.9),
    2: (22.58, 31.99, 27.22),
    3: (13.0, 66.12, 2.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.50679e-06, -7.99208e-10, 4.81444e-13, -1.74689e-16, 3.59817e-20),
    16: (0.0, -2.17519e-06, 3.05858e-09, -2.68615e-12, 2.33037e-15, 8.32786e-19),
    17: (0.0, -1.97934e-06, 3.49219e-09, -3.1613e-12, 2.73213e-15, 7.64582e-19),
}  # fmt: skip


def rows(d10, d17, d22):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (145.17014, 3.0, 1.772499),  # 1
        (29.67131, 20.27934, None),
        (-83.50875, 2.0, 1.696797),
        (54.23801, 0.2, None),
        (51.45567, 6.07171, 1.85478),  # 5
        (130.5, 2.99205, None),
        (225.36754, 7.87693, 1.496999),
        (-69.99417, 0.15369, None),
        (-267.94137, 2.0, 1.772499),
        (199.59718, d10, None),  # 10
        (-154856.85999, 5.13719, 1.51633),
        (-118.83885, 0.2, None),
        (85.50323, 12.83275, 1.59522),
        (-55.16316, 2.0, 1.85478),
        (-107.13276, 0.2, None),  # 15
        (258.24126, 5.32192, 1.583126),
        (-176.74761, d17, None),
        (-72.43254, 1.0, 1.651597),
        (112.26397, 1.2, None),
        (-148.48145, 1.0, 1.834),  # 20
        (41.15553, 4.25211, 1.805181),
        (-207.22494, d22, None),
        (0.0, 2.29891, None),
        (56.83698, 3.99881, 1.729157),
        (-91.55085, 1.2, 1.720467),  # 25
        (354.0025, 17.77415, None),
        (116.29624, 1.2, 1.654115),
        (64.60211, 3.60724, 1.496999),
        (-119.30244, 6.75821, None),
        (85.22775, 6.17293, 1.43875),  # 30
        (-24.88647, 0.38396, None),
        (-24.69675, 1.2, 1.720467),
        (-69.60366, 43.27, None),  # 33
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
