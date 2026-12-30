"""Zoom lens, 11 elements, 30.9 to 147.8616 mm, f/4.24 to 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d16, d20
    1: (1.3333, 7.088, 3.4753, 18.2872, 8.387233),
    2: (11.8161, 3.7091, 4.1343, 10.5172, 27.878261),
    3: (27.0135, 1.8181, 5.212, 1.8181, 72.210477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.279, 4.21055e-05, 8.4046e-08, 1.49447e-09, -1.65128e-11),
    17: (0.0, 2.3457e-05, 1.00537e-07, -9.75877e-10, 7.45322e-12),
}  # fmt: skip


def rows(d3, d8, d11, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (39.8404, 4.8483, 1.48749),  # 1
        (-63.1155, 1.3333, 1.84666),
        (-137.3831, d3, None),
        (-103.5869, 0.9697, 1.835),
        (14.5802, 3.3938, None),  # 5
        (18.4802, 3.9999, 1.71736),
        (-24.2667, 0.9697, 1.835),
        (83.2334, d8, None),
        (64.955, 1.8181, 1.6228),
        (-34.6927, 1.2121, None),  # 10
        (0.0, d11, None),
        (-13.4676, 2.1817, 1.54814),
        (-11.9707, 0.9697, 1.84666),
        (-24.7756, 0.1212, None),
        (76.3364, 3.0302, 1.56384),  # 15
        (-13.526, d16, None),
        (-55.5207, 2.909, 1.58518),
        (-24.1618, 4.4847, None),
        (-13.7967, 1.4545, 1.7725),
        (-304.482, d20, None),  # 20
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
