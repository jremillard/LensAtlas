"""Zoom lens, 7 elements, 36 to 67.9 mm, f/4.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (10.778, 6.998493),
    2: (5.548, 20.529896),
    3: (2.003, 37.829533),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 4.0296e-05, 5.3877e-08, 1.0126e-09),
    11: (0.0, -1.3518e-05, 8.8531e-08, -1.8306e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (20.504, 2.0, 1.744),  # 1
        (34.663, 2.5, None),
        (-18.065, 1.8, 1.72825),
        (0.0, 1.6, None),
        (6442.816, 3.37, 1.59551),  # 5
        (-37.902, 0.16, None),
        (37.266, 3.5, 1.55963),
        (-20.105, 0.53, None),
        (0.0, d9, None),
        (774.053, 4.12, 1.51454),  # 10
        (-16.899, 0.34, None),
        (-23.288, 2.18, 1.72916),
        (128.621, 5.0, None),
        (-11.43, 1.86, 1.72916),
        (-25.669, d15, None),  # 15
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
