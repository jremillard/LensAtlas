"""Zoom lens, 10 elements, 2.9 to 62.6 mm, f/1.85 to 3.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.14  # no value depends on it

POSITIONS = {  # d5, d11, d16, d21
    1: (0.66, 18.64, 8.06, 3.305363),
    2: (13.48, 5.81, 4.48, 6.89125),
    3: (17.1, 2.19, 10.07, 1.300494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-2.73676, 0.000642726, -2.08804e-05, -6.98888e-07, 6.82311e-08, -2.47029e-09),
    14: (-3.23379, 0.00024815, -3.91968e-05, 1.06317e-06, 1.98508e-10, -1.45553e-09),
}  # fmt: skip


def rows(d5, d11, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (34.936, 0.99, 1.84666),  # 1
        (18.442, 3.5, 1.603112),
        (-228.46, 0.15, None),
        (16.847, 2.35, 1.696797),
        (44.802, d5, None),  # 5
        (38.218, 0.65, 1.834),
        (4.093, 1.57, None),
        (-9.38, 0.6, 1.696797),
        (9.58, 0.9, None),
        (10.26, 1.5, 1.92286),  # 10
        (77.484, d11, None),
        (0.0, 0.8, None),
        (7.139, 3.5, 1.5247),
        (-18.753, 0.13, None),
        (8.945, 0.6, 1.84666),  # 15
        (5.811, d16, None),
        (9.307, 2.8, 1.51633),
        (-5.612, 0.55, 1.805181),
        (-10.444, 2.0, None),
        (0.0, 2.92, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
