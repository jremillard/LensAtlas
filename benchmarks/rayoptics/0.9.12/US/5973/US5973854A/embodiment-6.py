"""Zoom lens, 15 elements, 22.5 to 312 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (0.899, 27.519, 4.398, 5.0, 32.651706),
    2: (33.934, 14.252, 1.437, 17.988, 53.651861),
    3: (60.018, 0.7, 0.198, 16.292, 63.652436),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, 5.2706e-06, -2.2246e-08, 7.1694e-10, -9.2114e-12, 6.6032e-14, -2.4657e-16, 3.7584e-19),
    25: (0.0, -5.6236e-06, 8.4829e-09, -8.7959e-09, -8.8183e-12, 7.9028e-13, 2.1851e-14, -2.7542e-16),
    26: (0.0, 6.9231e-05, 2.903e-07, -1.0139e-08, -4.1417e-11, 2.103e-12, 1.631e-14, -3.3318e-16),
}  # fmt: skip


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (100.253, 1.6, 1.834),  # 1
        (53.919, 7.5, 1.4931),
        (-1140.485, 0.1, None),
        (53.626, 6.2, 1.4931),
        (415.515, d5, None),  # 5
        (89.213, 1.0, 1.8042),
        (16.009, 6.93, None),
        (-40.001, 1.0, 1.7545),
        (50.505, 0.1, None),
        (30.758, 3.44, 1.75),  # 10
        (-30.7, 1.1, None),
        (-20.939, 1.0, 1.7545),
        (-1283.532, d13, None),
        (0.0, 0.1, None),
        (19.662, 4.1, 1.48749),  # 15
        (-55.35, 0.1, None),
        (21.253, 3.527, 1.48749),
        (369.133, 1.546, None),
        (-31.623, 1.0, 1.80741),
        (45.095, d20, None),  # 20
        (21.838, 3.93, 1.51823),
        (-37.98, 0.1, None),
        (-908.612, 2.04, 1.75),
        (-40.9, 1.5, None),
        (-56.331, 1.0, 1.834),  # 25
        (27.611, 0.1, None),
        (15.015, 1.0, 1.48749),
        (15.081, d28, None),
        (26.651, 1.645, 1.713),
        (32.166, d30, None),  # 30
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
