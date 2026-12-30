"""Zoom lens, 10 elements, 6.62 to 45.35 mm, f/3.39 to 5.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d11, d17, d19
    1: (0.52, 14.87, 4.34, 5.59),
    2: (5.99, 7.66, 9.81, 6.28),
    3: (10.73, 0.77, 14.71, 3.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 3.59203e-05, -4.72285e-08, -3.21644e-11, 1.24013e-12, 0.0),
    5: (0.0, 0.000657952, -8.50187e-06, 1.78708e-07, -1.22119e-09, 0.0),
    13: (0.0, -0.00106776, -1.41521e-05, -2.73899e-06, 2.07446e-07, 0.0),
    14: (0.0, 0.000677095, 2.56673e-05, -4.33897e-06, 5.88569e-07, 0.0),
    18: (0.0, 0.00015446, 9.65081e-06, -6.32991e-07, 2.45318e-08, -4.09182e-10),
}  # fmt: skip


def rows(d4, d11, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (25.0, 0.8, 1.94595),  # 1
        (17.159, 0.15, None),
        (14.915, 3.51, 1.6935),
        (-47.815, d4, None),
        (-16.138, 0.05, 1.52288),  # 5
        (-40.492, 0.75, 1.83481),
        (25.804, 1.49, None),
        (-12.406, 0.65, 1.883),
        (11.312, 0.48, None),
        (16.986, 1.85, 1.94595),  # 10
        (-50.96, d11, None),
        (0.0, 0.5, None),
        (4.402, 2.54, 1.51633),
        (-18.772, 0.15, None),
        (5.696, 1.01, 1.48749),  # 15
        (6.606, 0.45, 2.00069),
        (3.368, d17, None),
        (21.508, 2.5, 1.58313),
        (-21.022, d19, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 23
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
