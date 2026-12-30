"""Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.1 to 3.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d8, d13, d15, d17
    1: (11.029, 1.37, 4.129, 0.7509651),
    2: (3.671, 6.91, 3.385, 1.030376),
    3: (0.998, 12.832, 2.697, 0.7561721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00043313297, -0.00010070798, 8.412683e-06, -2.6384097e-07),
    6: (0.0, -0.00030789841, -0.00011170196, 6.6705245e-06, -2.4941305e-07),
    13: (0.0, 0.0015633769, 5.1050129e-05, 2.4266581e-07, 6.7988002e-07),
    14: (0.0, -0.0012218564, 0.00025134426, -5.3931767e-05, 4.379432e-06),
    15: (0.0, 0.00094953834, -2.7258786e-05, 2.8920117e-06, 0.0),
}  # fmt: skip


def rows(d8, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (131.891, 0.8, 1.51742),  # 1
        (11.659, 1.65, None),
        (0.0, 8.0, 1.84666),
        (0.0, 1.5, None),
        (35.321, 0.8, 1.522),  # 5
        (4.893, 1.276, None),
        (7.568, 2.0, 1.84666),
        (12.453, d8, None),
        (0.0, 0.65, None),
        (5.991, 4.909, 1.7545),  # 10
        (-9.32, 0.01, 1.514),
        (-9.32, 1.4, 1.84666),
        (26.705, d13, None),
        (-16.667, 3.678, 1.5251),
        (-6.042, d15, None),  # 15
        (0.0, 1.5, 1.5168),
        (0.0, d17, None),  # 17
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
