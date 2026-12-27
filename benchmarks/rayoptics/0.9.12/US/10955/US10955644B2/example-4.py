"""US10955644B2/example-4: zoom lens, 22 elements, 101.71 to 391.16 mm, f/4.32 to 5.71. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d6, d11, d27, d30, d33
    1: (101.71, 4.32, 7.22, 78.82, 3.0, 6.38, 9.71),
    2: (199.48, 4.66, 41.83, 38.08, 6.2, 3.92, 15.11),
    3: (391.16, 5.71, 58.83, 1.5, 2.99, 21.6, 20.21),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (0.0, -8.31494e-06, -4.96017e-09, -1.05386e-11),
}  # fmt: skip


def rows(d6, d11, d27, d30, d33):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (145.311, 3.0, (1.48749, 70.23)),  # 1
        (120.467, 9.38, (1.497, 81.54)),
        (-378.744, 0.2, None),
        (69.412, 2.6, (1.801, 34.97)),
        (50.247, 10.3, (1.43875, 94.66)),  # 5
        (122.514, d6, None),
        (-885.59, 2.2, (1.497, 81.54)),
        (31.393, 4.18, (1.85478, 24.8)),
        (53.663, 5.17, None),
        (-193.671, 1.8, (1.834, 37.16)),  # 10
        (82.578, d11, None),
        (53.081, 5.6, (1.71999, 50.23)),
        (-843.289, 0.5, None),
        (53.912, 7.33, (1.59282, 68.63)),
        (195.079, 0.27, None),  # 15
        (42.871, 6.89, (1.497, 81.54)),
        (-122.364, 1.79, (1.8919, 37.13)),
        (23.505, 6.5, (1.497, 81.54)),
        (1128.398, 6.14, None),
        (85.096, 4.0, (1.801, 34.97)),  # 20
        (-42.481, 1.25, (1.71999, 50.23)),
        (55.655, 6.63, None),
        (-75.846, 1.2, (1.8061, 40.92)),
        (97.0, 7.0, None),
        (0.0, 1.5, None),  # 25: stop
        (30.457, 4.0, (1.61881, 63.85)),
        (-70.217, d27, None),
        (213.63, 1.2, (1.7725, 49.6)),
        (19.889, 2.03, (1.76182, 26.52)),
        (30.081, d30, None),  # 30
        (-1071.904, 1.2, (1.7725, 49.6)),
        (23.827, 2.3, (1.64769, 33.79)),
        (54.464, d33, None),
        (125.357, 6.0, (1.69895, 30.13)),
        (-29.257, 0.2, None),  # 35
        (-30.509, 1.8, (1.94595, 17.98)),
        (-50.857, 42.25, None),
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
