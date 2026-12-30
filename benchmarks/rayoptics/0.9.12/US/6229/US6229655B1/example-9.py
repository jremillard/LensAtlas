"""Zoom lens, 6 elements, 5.4 to 10.5 mm, f/2.73 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (14.827, 1.0, 2.037785),
    2: (7.138, 2.921, 2.01504),
    3: (1.5, 5.663, 1.974123),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00024908, -6.2198e-08, 1.0295e-07),
    11: (0.0, 0.0039625, 0.00016585, 1.3563e-05),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (52.355, 1.1, 1.72677),  # 1
        (6.927, 3.324, None),
        (23.902, 1.94, 1.5834),
        (-100.448, d4, None),
        (0.0, 1.5, None),  # 5
        (5.036, 3.339, 1.77742),
        (-12.586, 0.234, None),
        (-10.396, 0.8, 1.7985),
        (16.524, 0.74, None),
        (-7.142, 1.2, 1.5834),  # 10
        (-26.834, d11, None),
        (15.086, 2.096, 1.48749),
        (-14.941, 0.5, None),
        (0.0, 3.4, 1.54426),
        (0.0, d15, None),  # 15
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
