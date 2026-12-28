"""US7646418B2/embodiment-2: zoom lens, 14 elements, 17.02 to 63.42 mm, f/3.6 to 5.23. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d13, d18, d21, d24
    1: (17.02, 3.6, 1.0, 20.035, 20.771, 1.7),
    2: (34.04, 4.05, 12.128, 8.907, 11.435, 11.036),
    3: (63.42, 5.23, 20.235, 0.8, 5.402, 17.069),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -6.7074e-06, -2.7247e-09, 1.9894e-11),
    22: (0.0, -5.103e-06, 1.0135e-08, -4.1407e-11),
}  # fmt: skip


def rows(d13, d18, d21, d24):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (178.908, 3.09, (1.51742, 52.2)),  # 1
        (0.0, 0.2, None),
        (66.286, 1.5, (1.8042, 46.5)),
        (24.894, 5.573, None),
        (87.956, 1.5, (1.8042, 46.5)),  # 5
        (32.071, 5.551, None),
        (0.0, 28.094, (1.834, 37.3)),
        (0.0, 1.0, None),
        (62.786, 3.881, (1.7552, 27.5)),
        (-89.544, 0.2, None),  # 10
        (39.747, 1.0, (1.92286, 20.9)),
        (21.225, 5.379, (1.62041, 60.3)),
        (-82.747, d13, None),
        (0.0, 1.0, (1.883, 40.8)),
        (28.164, 3.06, None),  # 15
        (-34.4, 0.9, (1.883, 40.8)),
        (19.006, 2.645, (1.92286, 20.9)),
        (100.0, d18, None),
        (40.496, 2.926, (1.73077, 40.5)),
        (-88.722, 2.5, None),  # 20
        (0.0, d21, None),  # 21: stop
        (74.106, 4.515, (1.6935, 53.2)),
        (-21.667, 1.0, (1.84666, 23.8)),
        (-40.381, d24, None),
        (-16337.01, 1.0, (1.90366, 31.3)),  # 25
        (20.0, 5.663, (1.58144, 40.9)),
        (-78.42, 1.019, None),
        (0.0, 74.3, (1.65844, 50.9)),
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
