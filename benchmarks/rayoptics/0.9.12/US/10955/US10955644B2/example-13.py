"""US10955644B2/example-13: zoom lens, 28 elements, 191.11 to 489.65 mm, f/5.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, d5, d10, d26, d29, d32, d47
    1: (191.11, 5.72, 22.15, 70.41, 4.1, 21.3, 3.65, 29.01),
    2: (299.78, 5.72, 58.58, 33.98, 6.69, 18.69, 3.67, 29.01),
    3: (489.65, 5.72, 91.06, 1.5, 3.81, 21.6, 3.64, 29.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (0.0, -7.7579e-06, 5.19318e-11, -1.38826e-11, 2.04906e-13),
    26: (0.0, 6.79048e-06, -2.80188e-09, -8.54943e-13, 2.19885e-13),
}  # fmt: skip


def rows(d5, d10, d26, d29, d32, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (186.56, 7.92, (1.48749, 70.23)),  # 1
        (-2210.98, 0.3, None),
        (155.505, 3.0, (1.72047, 34.71)),
        (92.44, 11.8, (1.43875, 94.66)),
        (3662.903, d5, None),  # 5
        (-1315.4, 1.9, (1.48749, 70.23)),
        (45.851, 6.5, (1.84666, 23.78)),
        (68.617, 5.74, None),
        (-145.47, 1.7, (1.7725, 49.6)),
        (184.725, d10, None),  # 10
        (89.508, 6.66, (1.744, 44.78)),
        (-230.408, 19.2, None),
        (50.748, 6.83, (1.497, 81.54)),
        (-96.508, 2.0, (1.881, 40.14)),
        (71.593, 0.25, None),  # 15
        (35.629, 10.0, (1.8081, 22.76)),
        (23.15, 6.5, (1.43875, 94.66)),
        (168.72, 3.5, None),
        (77.949, 3.8, (1.83481, 42.73)),
        (-74.361, 0.9, (1.53996, 59.46)),  # 20
        (33.975, 11.37, None),
        (-45.008, 0.9, (1.70154, 41.24)),
        (446.846, 3.0, None),
        (0.0, 1.0, None),  # 24: stop
        (28.561, 9.24, (1.58313, 59.38)),  # 25
        (-46.437, d26, None),
        (152.108, 1.0, (1.883, 40.76)),
        (28.638, 2.0, (1.85478, 24.8)),
        (28.459, d29, None),
        (-979.818, 2.3, (1.85478, 24.8)),  # 30
        (-28.039, 1.0, (1.71999, 50.23)),
        (25.246, d32, None),
        (29.339, 4.0, (1.6134, 44.27)),
        (131.851, 1.75, None),
        (15.345, 5.91, (1.48749, 70.23)),  # 35
        (-59.84, 0.21, None),
        (53.422, 0.9, (1.497, 81.54)),
        (21.184, 3.25, None),
        (-38.458, 0.9, (1.881, 40.14)),
        (19.625, 6.0, (1.65412, 39.68)),  # 40
        (-11.985, 0.9, (1.881, 40.14)),
        (21.48, 0.82, None),
        (27.434, 3.2, (1.738, 32.26)),
        (-43.105, 4.25, None),
        (-7634.218, 4.2, (1.738, 32.26)),  # 45
        (-22.311, 1.32, (1.8081, 22.76)),
        (-49.0, d47, None),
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
