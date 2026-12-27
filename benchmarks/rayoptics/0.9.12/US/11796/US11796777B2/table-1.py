"""US11796777B2/table-1: zoom lens, 16 elements, 6.754 to 155.863 mm, f/1.65 to 4.99. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d14, d20, d23, d28
    1: (6.754, 1.6473, 0.955, 37.5933, 1.429, 14.655, 10.2223),
    2: (78.3064, 4.376, 32.2686, 6.2797, 13.7638, 5.7445, 6.7981),
    3: (155.8625, 4.99, 37.2483, 1.3, 9.6363, 13.0704, 3.5999),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-6.82425, 6.71059e-05, -1.28979e-06, -2.2195e-08, 3.79256e-10, -1.27271e-12),
    14: (-10.0, 9.90165e-05, -1.85285e-06, 1.80642e-10, -2.47129e-11, 1.69396e-12),
    16: (0.0723002, -1.00114e-05, -1.73186e-07, 2.06559e-09, -2.15916e-12, 0.0),
    17: (2.86949, 4.23935e-05, -1.39545e-07, 2.20987e-09, -1.60939e-12, 0.0),
    24: (-1.53905, -6.74771e-06, 2.25878e-07, -2.25906e-09, 7.72606e-11, -3.53885e-12),
    25: (-1.45478, 9.15364e-05, -2.36607e-07, -1.01907e-08, 2.15078e-10, -4.16134e-12),
}  # fmt: skip


def rows(d7, d14, d20, d23, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.1976, 1.1, (1.84666, 23.78)),  # 1
        (57.5905, 6.3, (1.497, 81.61)),
        (-939.8475, 0.15, None),
        (53.4899, 5.05, (1.497, 81.61)),
        (402.8046, 0.15, None),  # 5
        (43.5189, 3.2, (1.6968, 55.46)),
        (78.2228, d7, None),
        (50.217, 0.7, (1.91082, 35.25)),
        (12.177, 3.7117, None),
        (-62.2615, 0.7, (1.90043, 37.37)),  # 10
        (14.0, 3.3, (1.98612, 16.48)),
        (208.9337, 1.1316, None),
        (-26.8364, 0.8, (1.8537, 40.6)),
        (-500.0, d14, None),
        (0.0, 0.6, None),  # 15: stop
        (29.8008, 3.8, (1.59201, 67.02)),
        (-36.0015, 0.15, None),
        (19.0908, 0.6, (1.92286, 18.9)),
        (14.4921, 6.0, (1.437, 95.1)),
        (-24.5409, d20, None),  # 20
        (-53.4424, 1.7, (1.95906, 17.47)),
        (-25.6932, 0.6, (1.6968, 55.46)),
        (15.0753, d23, None),
        (25.732, 4.0, (1.59201, 67.02)),
        (-13.5375, 0.1, None),  # 25
        (-28.142, 0.6, (1.83481, 42.72)),
        (11.9183, 5.95, (1.55032, 75.5)),
        (-14.2198, d28, None),
        (0.0, 2.4, (1.5168, 64.2)),
        (0.0, 1.6248, None),  # 30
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
