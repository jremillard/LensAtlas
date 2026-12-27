"""US12007540B2/example-2: zoom lens, 17 elements, 72.141 to 291.428 mm, f/4.12 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d13, d19, d22, d27
    1: (72.141, 4.12, 2.0, 19.259, 13.766, 2.443, 3.081),
    2: (127.921, 5.01, 24.025, 7.396, 7.11, 9.099, 14.634),
    3: (291.428, 5.77, 71.073, 1.593, 14.533, 1.676, 32.795),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    14: (0.0, -6.9197039e-06, 3.1529754e-07, -8.1246276e-09, -4.4927075e-09, 3.8362924e-10, 7.0468495e-12, -1.6779529e-12),
    15: (0.0, 6.5219336e-06, 4.0780655e-07, -4.3136424e-08, -6.4873191e-10, 3.0302497e-10, -5.2661685e-12, -1.1131712e-12),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (167.01465, 2.0, (1.6398, 34.47)),  # 1
        (82.60449, 5.816, (1.48749, 70.44)),
        (-1715.53128, 0.15, None),
        (101.37001, 4.537, (1.4139, 100.82)),
        (2079.05214, d5, None),  # 5
        (55.79937, 1.0, (1.804, 46.53)),
        (33.51107, 5.539, (1.51633, 64.14)),
        (-109.91376, 3.184, None),
        (-749.86211, 1.01, (1.804, 46.53)),
        (16.05746, 4.358, (1.84666, 23.78)),  # 10
        (35.66158, 3.95, None),
        (-30.59571, 1.0, (1.83481, 42.74)),
        (-367.07563, d13, None),
        (35.18587, 4.675, (1.51633, 64.06)),
        (-122.22637, 0.15, None),  # 15
        (47.09115, 1.0, (1.68893, 31.07)),
        (22.01883, 7.01, (1.497, 81.54)),
        (-42.9136, 2.0, None),
        (0.0, d19, None),  # 19: stop
        (31.67685, 1.0, (1.83481, 42.74)),  # 20
        (18.7766, 4.325, (1.618, 63.33)),
        (352.49047, d22, None),
        (37.09716, 1.0, (1.8515, 40.78)),
        (13.94985, 3.067, None),
        (-986.30972, 1.01, (1.51633, 64.14)),  # 25
        (12.31791, 2.673, (1.64769, 33.79)),
        (40.71083, d27, None),
        (-67.80415, 2.735, (1.58144, 40.75)),
        (-32.14071, 32.609, None),
        (0.0, 2.85, (1.54763, 54.99)),  # 30
        (0.0, 1.132, None),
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
