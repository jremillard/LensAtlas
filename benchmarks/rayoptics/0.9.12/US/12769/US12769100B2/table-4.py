"""US12769100B2/table-4: zoom lens, 20 elements, 41.208 to 388.127 mm, f/4.1 to 7.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d10, d12, d22, d27, d29, d34
    1: (41.208, 4.1, 1.0, 11.626, 28.769, 2.0, 1.996, 15.241, 13.479),
    2: (126.41, 6.5, 30.21, 7.36, 12.583, 2.418, 6.511, 10.726, 35.398),
    3: (388.127, 7.3, 55.215, 6.812, 1.0, 2.0, 1.997, 15.24, 66.879),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -7.77392e-06, -2.66664e-09, 3.20187e-11, -2.38381e-13, 5.83556e-16),
    22: (0.0, 2.1046e-06, -3.44074e-09, 2.85676e-11, -2.7024e-13, 7.35697e-16),
    23: (0.0, -1.75463e-05, -4.19083e-08, 2.62623e-11, -1.07886e-12, 1.20097e-15),
    24: (0.0, 4.54385e-07, -3.31177e-08, 0.0, 0.0, 0.0),
    25: (0.0, 0.0, 0.0, -5.21278e-11, -4.4747e-13, 6.52249e-16),
}  # fmt: skip


def rows(d5, d10, d12, d22, d27, d29, d34):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (111.112, 0.8, (1.91082, 35.25)),  # 1
        (71.088, 7.032, (1.437, 95.1)),
        (-643.286, 0.2, None),
        (65.679, 6.579, (1.437, 95.1)),
        (2188.473, d5, None),  # 5
        (299.301, 1.0, (1.8042, 46.5)),
        (27.199, 2.782, None),
        (80.412, 0.8, (1.8042, 46.5)),
        (16.961, 8.074, (1.77047, 29.74)),
        (-1053.348, d10, None),  # 10
        (-29.452, 0.8, (1.618, 63.39)),
        (-402.633, d12, None),
        (0.0, 0.2, None),  # 13: stop
        (34.41, 3.977, (1.92119, 23.96)),
        (216.742, 0.2, None),  # 15
        (31.728, 5.49, (1.5168, 64.2)),
        (-89.103, 0.8, (2.001, 29.13)),
        (23.286, 4.633, (1.5168, 64.2)),
        (187.606, 0.2, None),
        (33.2, 0.8, (1.8707, 40.73)),  # 20
        (22.135, 5.684, (1.51633, 64.06)),
        (-147.89, d22, None),
        (57.367, 7.065, (1.61881, 63.85)),
        (-34.92, 0.7, None),
        (-40.685, 0.8, (2.001, 29.13)),  # 25
        (55.601, 8.122, (1.6727, 32.17)),
        (-30.562, d27, None),
        (42.904, 0.8, (1.497, 81.61)),
        (21.883, d29, None),
        (-195.786, 4.088, (1.85478, 24.8)),  # 30
        (-22.937, 0.8, (1.72916, 54.67)),
        (81.382, 4.143, None),
        (-22.431, 0.8, (1.72916, 54.67)),
        (-53.956, d34, None),
        (0.0, 2.5, (1.5168, 64.2)),  # 35
        (0.0, 1.0, None),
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
