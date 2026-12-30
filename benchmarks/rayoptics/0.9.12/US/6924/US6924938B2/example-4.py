"""Zoom lens, 12 elements, 7.689 to 33.064 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19, d21, d25
    1: (1.0, 13.998, 6.67, 3.688, 2.209, 2.314343),
    2: (7.772, 7.205, 3.453, 4.501, 5.959, 0.972569),
    3: (13.945, 1.053, 1.0, 3.66859, 9.20647, 0.964446),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.269, -3.464e-06, -2.33e-09, -1.572e-10, 5.415e-13),
    6: (342.566, 6.456e-05, -6.388e-07, 3.854e-09, -8.387e-11),
    12: (-2.213, 0.0001125, -2.702e-06, 1.473e-07, -5.625e-09),
    14: (-1.535, -7.893e-05, 7.904e-07, -5.165e-08, 8.763e-10),
    20: (-0.886, -1.084e-05, -2.426e-06, 1.491e-07, -1.923e-09),
}  # fmt: skip


def rows(d5, d10, d13, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (39.503, 1.2, 1.84666),  # 1
        (21.996, 1.698, 1.62041),
        (30.197, 0.1, None),
        (17.527, 3.047, 1.72916),
        (200.671, d5, None),  # 5
        (155.019, 0.8, 1.834),
        (6.861, 2.456, None),
        (-16.851, 0.8, 1.48749),
        (9.243, 2.0, 1.80518),
        (83.105, d10, None),  # 10
        (0.0, 1.0, None),
        (11.21, 1.377, 1.48749),
        (37.911, d13, None),
        (9.969, 2.748, 1.48749),
        (-19.173, 0.1, None),  # 15
        (13.122, 0.809, 1.84666),
        (8.048, 1.989, 1.5168),
        (17.504, 1.001, 1.8061),
        (7.528, d19, None),
        (10.939, 5.033, 1.48749),  # 20
        (59.964, d21, None),
        (0.0, 0.927, 1.54892),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.5),
        (0.0, d25, None),  # 25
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
