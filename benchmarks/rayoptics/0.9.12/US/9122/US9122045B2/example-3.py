"""US9122045B2/example-3: zoom lens, 14 elements, 1 to 1.7 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9, d12, d14, d23, d27; F/4 is assumed, no result depends on it
    1: (1.0, 1.6, 1.189, 0.994, 0.245, 0.18, 0.017, -0.005934),
    2: (1.37, 4.0, 0.628, 0.675, 0.307, 0.68, 0.333, -0.009726),
    3: (1.7, 4.0, 0.371, 0.235, 0.438, 1.07, 0.508, -0.012423),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    1: (-1.50823, 2.3913e-01, 7.2491e-01, -2.29997e+00, 2.79373e+00, -1.52812e+00, 1.7657e-01, -1.0026e-01, 1.04944e+00, -2.08461e+00, 1.90525e+00, -4.3687e-01, -4.5186e-01, 2.3609e-01),
    2: (178.1609, 2.7236e-01, 1.6616e-01, 6.928e-01, -6.57481e+00, 1.72104e+01, -2.29427e+01, 1.46132e+01, -4.1439e-01, 9.2439e-01, -1.89029e+01, 3.03862e+01, -2.06263e+01, 5.45742e+00),
}  # fmt: skip


def rows(d4, d9, d12, d14, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-4.054, 0.178, (1.491, 57.58)),  # 1: stop
        (-43.887, 0.541, None),
        (-2.313, 0.066, (1.5891, 61.14)),
        (1.966, d4, None),
        (9.287, 0.194, (1.804, 46.57)),  # 5
        (-5.374, 0.007, None),
        (2.716, 0.316, (1.801, 34.97)),
        (-3.711, 0.062, (1.8052, 25.42)),
        (43.6, d9, None),
        (-3.364, 0.057, (1.5481, 45.79)),  # 10
        (1.632, 0.354, (1.618, 63.33)),
        (-2.95, d12, None),
        (1.935, 0.127, (1.804, 46.57)),
        (4.36, d14, None),
        (-2.991, 0.041, (1.5673, 42.82)),  # 15
        (1.207, 0.139, None),
        (-6.742, 0.113, (1.7995, 42.22)),
        (-1.644, 0.052, None),
        (-0.945, 0.045, (1.7847, 26.29)),
        (1.597, 0.252, (1.7292, 54.68)),  # 20
        (-1.633, 0.283, None),
        (20.659, 0.19, (1.8, 29.84)),
        (-2.366, d23, None),
        (2.753, 0.248, (1.618, 63.33)),
        (-3.461, 0.55, None),  # 25
        (0.0, 1.034, (1.5163, 64.14)),
        (0.0, d27, None),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
