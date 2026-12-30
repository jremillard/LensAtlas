"""Zoom lens, 7 elements, 39.135 to 101.834 mm, f/4.6 to 8.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (15.99, 7.000752),
    2: (7.66, 30.813511),
    3: (2.5, 69.196709),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.45927, 1.15156e-05, -6.4269e-08, 2.95151e-09, -1.90111e-11),
    10: (0.5294, -9.19464e-06, -4.02511e-08, -7.62756e-10, 2.3735e-12),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (14.953, 2.17, 1.56732),  # 1
        (29.138, 1.82, None),
        (-17.728, 1.5, 1.835),
        (14.462, 4.18, 1.58913),
        (-21.904, 0.7, None),  # 5
        (57.954, 3.5, 1.58313),
        (-17.41, 0.5, None),
        (0.0, d8, None),
        (-83.199, 3.36, 1.70154),
        (-19.983, 2.46, None),  # 10
        (-13.845, 1.5, 1.7433),
        (-426.128, 2.94, None),
        (-21.051, 1.8, 1.5168),
        (-42.895, d14, None),  # 14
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
