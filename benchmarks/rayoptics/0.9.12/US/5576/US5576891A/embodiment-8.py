"""Zoom lens, 7 elements, 39.107 to 101.658 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.49, 7.326921),
    2: (7.85, 31.993385),
    3: (2.5, 71.697616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.48075, 6.55255e-06, -7.08462e-08, 3.17325e-09, 1.96026e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (19.007, 2.1, 1.56732),  # 1
        (49.557, 1.76, None),
        (-15.841, 1.5, 1.835),
        (16.644, 0.1, None),
        (15.838, 5.0, 1.58913),  # 5
        (-17.255, 0.6, None),
        (65.892, 3.44, 1.58313),
        (-21.7, 0.5, None),
        (0.0, d9, None),
        (-49.92, 2.78, 1.70154),  # 10
        (-20.647, 2.97, None),
        (-18.013, 1.5, 1.7433),
        (-432.626, 3.25, None),
        (-18.814, 1.8, 1.5168),
        (-44.515, d15, None),  # 15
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
