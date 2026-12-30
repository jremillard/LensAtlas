"""Zoom lens, 11 elements, 6 to 16.8 mm, f/3.6 to 4.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d15, d18
    1: (0.5, 6.927, 5.195, 0.763),
    2: (4.41, 3.082, 2.944, 2.95),
    3: (8.085, 0.5, 0.2, 4.601),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -9.74315e-05, 4.26731e-08, 2.06705e-08, -6.15153e-09),
    6: (0.0, -8.43346e-05, 1.88987e-06, -1.03418e-07, -2.79223e-09),
    12: (0.0, -0.000458625, -1.50826e-05, -7.82015e-07, -6.59676e-08),
    13: (0.0, -0.000300769, -6.91038e-06, -2.17307e-06, 2.40485e-08),
    16: (0.0, -0.000150825, 9.01371e-06, -8.12611e-07, 3.82105e-08),
}  # fmt: skip


def rows(d6, d11, d15, d18):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (20.2816, 0.8, 1.92286),  # 1
        (7.2151, 1.581, None),
        (0.0, 7.2, 1.835),
        (0.0, 0.283, None),
        (16.7513, 2.183, 1.7725),  # 5
        (-15.4553, d6, None),
        (206.7025, 0.701, 1.883),
        (9.1328, 0.842, None),
        (-14.4557, 0.5, 1.8042),
        (8.7736, 1.212, 1.92286),  # 10
        (29.7228, d11, None),
        (11.3658, 1.495, 1.816),
        (-27.3628, 0.809, None),
        (0.0, 1.0, None),
        (0.0, d15, None),  # 15
        (10.7122, 1.677, 1.6968),
        (-6.5804, 0.5, 1.883),
        (-20.8793, d18, None),
        (-120.1746, 0.5, 1.92286),
        (5.7933, 1.56, None),  # 20
        (9.558, 1.459, 1.48749),
        (-37.575, 1.247, None),
        (18.1603, 1.621, 1.48749),
        (-21.4035, 5.863, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, 0.5, None),  # 26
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
