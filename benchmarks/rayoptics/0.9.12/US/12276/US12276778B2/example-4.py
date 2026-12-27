"""US12276778B2/example-4: zoom lens, 20 elements, 20.596 to 53.345 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d16, d23, d28, d32, d37
    1: (20.596, 2.913, 35.517, 1.0, 7.164, 1.944, 3.108, 13.5),
    2: (33.148, 2.913, 15.071, 7.814, 4.514, 1.002, 4.05, 21.787),
    3: (53.345, 2.913, 1.0, 17.975, 1.0, 1.537, 3.515, 31.615),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.0291e-05, -4.81984e-08, 9.11528e-11, -9.01652e-14, 3.07113e-17),
    4: (0.0, 3.74711e-06, -5.91313e-08, 7.85838e-11, -5.00756e-14, -4.05707e-17),
    20: (0.0, 1.36212e-05, -9.21288e-08, 4.24191e-10, -3.69489e-13, -1.63945e-15),
    21: (0.0, 8.59121e-06, -7.02374e-08, 2.05865e-10, 9.26405e-13, -4.69778e-15),
    24: (0.0, -1.6311e-05, 2.89176e-08, -4.8343e-12, -3.06801e-13, 1.50822e-15),
    25: (0.0, 1.42534e-05, -4.44084e-10, 1.15503e-10, -6.36647e-13, 2.03056e-15),
}  # fmt: skip


def rows(d7, d16, d23, d28, d32, d37):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (168.421, 2.0, (1.72916, 54.67)),  # 1
        (28.362, 4.84, None),
        (41.856, 1.2, (1.6935, 53.2)),
        (26.046, 11.311, None),
        (-82.296, 0.8, (1.437, 95.1)),  # 5
        (68.463, 5.45, (2.001, 29.13)),
        (-321.166, d7, None),
        (63.832, 2.131, (1.92286, 20.88)),
        (100.694, 1.052, None),
        (71.569, 4.522, (1.72916, 54.67)),  # 10
        (-83.275, 0.2, None),
        (-122.989, 0.8, (2.00069, 25.46)),
        (35.749, 4.814, (1.59282, 68.62)),
        (-4132.498, 0.2, None),
        (40.536, 4.625, (1.72916, 54.67)),  # 15
        (0.0, d16, None),
        (0.0, 1.066, None),  # 17: stop
        (-1206.241, 2.457, (1.94595, 17.98)),
        (-70.546, 1.0, None),
        (-58.521, 0.8, (1.6935, 53.2)),  # 20
        (80.114, 5.727, None),
        (-22.528, 0.8, (1.8707, 40.73)),
        (-58.665, d23, None),
        (40.248, 6.301, (1.61881, 63.85)),
        (-30.824, 0.2, None),  # 25
        (151.784, 8.607, (1.55032, 75.5)),
        (-20.057, 0.8, (2.001, 29.13)),
        (-26.563, d28, None),
        (-212.879, 2.5, (1.94595, 17.98)),
        (-62.33, 0.296, None),  # 30
        (-102.952, 0.8, (1.8042, 46.5)),
        (29.66, d32, None),
        (30.202, 0.8, (1.95375, 32.32)),
        (17.974, 6.465, (1.59349, 67)),
        (90.359, 5.905, None),  # 35
        (-21.29, 0.8, (1.6968, 55.46)),
        (-31.233, d37, None),
        (0.0, 2.5, (1.5168, 64.2)),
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
