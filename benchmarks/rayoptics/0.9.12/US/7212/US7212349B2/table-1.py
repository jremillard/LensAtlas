"""Zoom lens, 7 elements, 7.73 to 25.5 mm, f/2.83 to 5.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (19.1488, 6.0246, 1.829809),
    2: (8.1969, 12.6944, 1.829695),
    3: (2.1165, 24.9179, 1.829351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3367, -0.00014462, -1.6486e-06, -2.7927e-08, -6.7978e-10),
    6: (-0.5041, -1.0249e-05, -4.0729e-07, -2.4808e-08, -1.4698e-09),
    7: (36.1078, 6.137e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (199.9089, 1.5, 1.8047),  # 1
        (6.4325, 2.2, None),
        (11.3632, 2.2, 1.84666),
        (34.1057, d4, None),
        (0.0, 0.4, None),  # 5
        (9.3771, 2.2, 1.589129),
        (-66.5953, 0.1, None),
        (8.0586, 2.6, 1.6968),
        (-12.6511, 0.8, 1.720467),
        (4.9389, 0.95, None),  # 10
        (129.8429, 1.3, 1.48749),
        (-26.0946, d12, None),
        (31.657, 1.95, 1.51633),
        (-31.657, 2.9565, None),
        (0.0, 2.0, 1.54437),  # 15
        (0.0, d16, None),  # 16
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
