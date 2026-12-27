"""US7952811B2/embodiment-2: zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.87 to 6.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (3.71, 2.87, 15.979, 3.036, 2.459),
    2: (7.99, 4.14, 6.072, 8.561, 2.465),
    3: (17.47, 6.1, 1.6, 20.597, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.25759e-03, -2.74004e-05, 2.79017e-07, -1.21596e-09),
    2: (0.0, -3.71139e-04, 9.0887e-05, -2.7269e-06, 1.1647e-08),
    3: (0.0, -1.64768e-03, 5.88422e-05, -1.54023e-06, 1.77084e-08),
    4: (0.0, -1.02198e-03, 3.33332e-05, -1.12716e-06, 2.02348e-08),
    6: (-2.36381, -5.30341e-04, -1.85814e-04, -2.90985e-06, -3.43982e-06),
    7: (4.23737, -5.00643e-04, -1.11059e-04, -2.13554e-05, -3.30322e-09),
    11: (0.0, 5.38581e-04, -4.36449e-05, 2.47117e-06, -6.54183e-08),
    12: (0.0, 1.2188e-03, -6.87382e-05, 3.02394e-06, -6.85585e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-26.914, 1.05, (1.85135, 40.1)),  # 1
        (6.496, 1.68, None),
        (7.158, 1.65, (2.00178, 19.3)),
        (11.811, d4, None),
        (0.0, 0.5, None),  # 5: stop
        (5.486, 1.9, (1.61881, 63.9)),
        (-10.012, 0.153, None),
        (8.894, 1.2, (1.83481, 42.7)),
        (82.637, 0.4, (1.74077, 27.8)),
        (3.351, d10, None),  # 10
        (43.343, 1.85, (1.6935, 53.2)),
        (-12.5, d12, None),
        (0.0, 0.3, (1.51872, 64.2)),
        (0.0, 0.72, None),
        (0.0, 0.5, (1.51872, 64.2)),  # 15
        (0.0, 0.6, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
