"""US8830593B2/example-4: zoom lens, 8 elements, 3.19 to 7.99 mm, f/1.85 to 3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d9, d17
    1: (3.19, 1.85, 12.11, 7.15, 0.0),
    2: (7.99, 3.1, 3.55, 0.96, 6.19),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (0.0, 1.97673389e-03, 1.87516095e-03, -8.83901056e-05, -3.46164616e-05, 3.39216521e-06, 2.83246128e-07, -3.2523425e-08, -1.62438093e-10, 4.02161038e-10, -4.93251419e-11, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -5.14428429e-04, 3.12292451e-03, -3.73387017e-04, -2.15361781e-05, 3.59181888e-06, 6.11999137e-07, 2.16820702e-08, -1.2600074e-08, -1.56205805e-09, 2.07287653e-10, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.94128295e-03, -1.23941301e-03, 6.08149148e-04, -8.51668505e-05, -4.934626e-06, 6.94019051e-07, 1.80217543e-07, 4.56975362e-09, -4.56633408e-10, -2.91798675e-10, 3.76317402e-11, -1.38781021e-11, -2.99033991e-12, 3.59472958e-13),
    11: (0.0, 1.86623411e-03, -3.36191383e-04, 4.06331604e-04, -2.1887643e-05, -9.60813947e-06, 1.17663239e-06, -6.42807894e-08, 6.62207183e-09, 3.67837311e-09, 6.28058891e-11, -1.70699217e-10, 3.16879777e-11, 2.08736136e-13, -8.60992007e-13),
}  # fmt: skip


def rows(d8, d9, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.0647, 0.8, (1.7859, 44.2)),  # 1
        (8.787, 3.39, None),
        (-12.0041, 1.68, (1.53389, 56)),
        (-13.2378, 0.72, None),
        (79.6843, 0.7, (1.83481, 42.7)),  # 5
        (6.0492, 2.4, None),
        (8.3918, 1.57, (1.92286, 18.9)),
        (12.8384, d8, None),
        (0.0, d9, None),  # 9: stop
        (11.5886, 1.5, (1.53389, 56)),  # 10
        (62.6674, 0.1, None),
        (9.3886, 4.14, (1.497, 81.5)),
        (-11.4819, 0.84, None),
        (14.3873, 0.7, (1.92286, 20.9)),
        (6.0411, 1.06, None),  # 15
        (18.2998, 2.26, (1.51742, 52.4)),
        (-14.571, d17, None),
        (0.0, 1.01, (1.51633, 64.1)),
        (0.0, 6.91, None),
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
