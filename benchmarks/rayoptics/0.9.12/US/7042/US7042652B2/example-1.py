"""Zoom lens, 8 elements, 6.3 to 17.96 mm, f/2.85 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (16.407, 5.634, 1.254764),
    2: (7.386, 11.475, 1.25536),
    3: (2.04, 21.34, 1.25703),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00044744945, -1.1591475e-05, 1.1216973e-07, 7.6497065e-11),
    2: (0.0, -6.47812e-05, -1.0092577e-05, -7.326179e-07, 0.0),
    6: (0.0, -0.00041852051, -2.7252435e-06, -4.2991635e-07, 8.0492163e-09),
    12: (0.0, -0.00073806365, -2.5886647e-05, -2.0251834e-06, 0.0),
    13: (0.0, -0.00045229979, -2.3849633e-05, -1.3301782e-06, 0.0),
    14: (0.0, -0.00020237701, 2.0784626e-06, -4.6895795e-08, 0.0),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-30.0, 1.8, 1.53048),  # 1
        (5.697, 3.2, None),
        (10.514, 2.4, 1.84666),
        (16.914, d4, None),
        (0.0, 0.4, None),  # 5
        (7.9, 2.74, 1.53048),
        (-31.432, 1.0, None),
        (57.218, 1.795, 1.835),
        (-5.982, 0.01, 1.514),
        (-5.982, 1.5, 1.6727),  # 10
        (6.5, 1.5, None),
        (10.319, 1.8, 1.53048),
        (51.261, d13, None),
        (20.473, 2.6, 1.53048),
        (-22.367, 1.96, None),  # 15
        (0.0, 0.5, 1.54426),
        (0.0, 1.0, None),
        (0.0, 0.5, 1.5168),
        (0.0, d19, None),  # 19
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
