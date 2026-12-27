"""US9013789B2/example-1: zoom lens, 8 elements, 3.18 to 7.95 mm, f/1.85 to 3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d9, d17
    1: (3.18, 1.85, 12.1, 7.13, 0.0),
    2: (7.95, 3.1, 3.55, 0.96, 6.17),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, 3.92552657e-04, 1.63491671e-03, -5.9824347e-05, -3.12580573e-05, 3.08631891e-06, 2.06084921e-07, -3.30656971e-08, 7.50984913e-10, 4.80884982e-10, -6.15184533e-11, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.78198417e-03, 2.96047622e-03, -3.54470466e-04, -2.14656523e-05, 3.49680699e-06, 5.77269401e-07, 1.80867183e-08, -1.28540306e-08, -1.51109077e-09, 2.22386867e-10, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.88211972e-03, -1.21236781e-03, 6.04426291e-04, -8.55374397e-05, -4.99070718e-06, 6.90562953e-07, 1.79754879e-07, 4.73691904e-09, -4.62119417e-10, -2.98496187e-10, 3.48467387e-11, -1.45151464e-11, -3.10163706e-12, 3.84723135e-13),
    11: (0.0, 1.76860217e-03, -2.69165382e-04, 3.95866507e-04, -2.23064469e-05, -9.5228826e-06, 1.17774794e-06, -6.42044665e-08, 6.39130198e-09, 3.66073819e-09, 5.76274981e-11, -1.74712784e-10, 3.01771364e-11, -4.20522148e-13, -7.01830246e-13),
}  # fmt: skip


def rows(d8, d9, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.791, 0.8, (1.7859, 44.2)),  # 1
        (8.7843, 3.04, None),
        (-22.1777, 2.1, (1.53389, 56)),
        (-18.395, 0.67, None),
        (158.3861, 0.7, (1.7859, 44.2)),  # 5
        (5.9611, 2.5, None),
        (8.191, 1.53, (1.92286, 18.9)),
        (11.8859, d8, None),
        (0.0, d9, None),  # 9: stop
        (11.4416, 1.5, (1.53389, 56)),  # 10
        (58.5954, 0.1, None),
        (9.4968, 4.15, (1.497, 81.5)),
        (-11.2458, 0.9, None),
        (14.6399, 0.7, (1.92286, 20.9)),
        (6.0474, 1.02, None),  # 15
        (17.2969, 2.25, (1.51742, 52.4)),
        (-15.0096, d17, None),
        (0.0, 1.01, (1.51633, 64.1)),
        (0.0, 6.84, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
