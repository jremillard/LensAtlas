"""US12276778B2/example-6: zoom lens, 19 elements, 25.754 to 48.493 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d13, d19, d24, d27, d34
    1: (25.754, 2.06, 24.459, 1.0, 7.382, 0.995, 2.944, 13.5),
    2: (35.344, 2.06, 12.31, 8.274, 4.306, 2.58, 8.12, 13.5),
    3: (48.493, 2.06, 3.764, 16.208, 1.0, 4.895, 15.359, 13.556),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.21752e-06, -4.89582e-09, 1.47094e-11, -1.95149e-14, 8.00285e-18),
    4: (0.0, -2.79969e-06, -8.18423e-09, 1.12447e-11, -1.37216e-14, -4.64367e-18),
    20: (0.0, -5.34305e-06, 1.13979e-08, -8.78809e-12, 2.46977e-14, 1.38035e-16),
    21: (0.0, 5.27908e-06, 6.79943e-09, 1.92029e-11, -6.70208e-14, 3.06102e-16),
    33: (0.0, -2.54128e-06, 1.66629e-08, -1.27269e-10, 4.1527e-13, -5.25754e-16),
}  # fmt: skip


def rows(d6, d13, d19, d24, d27, d34):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (211.606, 2.0, (1.6968, 55.46)),  # 1
        (30.1, 7.019, None),
        (135.962, 1.5, (1.59201, 67.02)),
        (33.342, 1.772, None),
        (48.195, 4.613, (1.92119, 23.96)),  # 5
        (151.562, d6, None),
        (89.065, 2.068, (1.72916, 54.67)),
        (164.533, 2.775, None),
        (78.039, 5.645, (1.497, 81.61)),
        (-57.292, 1.5, (1.85478, 24.8)),  # 10
        (331.746, 0.2, None),
        (60.491, 5.739, (1.72916, 54.67)),
        (-88.808, d13, None),
        (0.0, 2.293, None),  # 14: stop
        (-84.485, 2.123, (1.92286, 20.88)),  # 15
        (-54.984, 0.8, (1.755, 52.32)),
        (199.518, 4.461, None),
        (-29.701, 0.8, (1.6968, 55.46)),
        (-107.492, d19, None),
        (78.018, 6.816, (1.76802, 49.24)),  # 20
        (-42.832, 0.2, None),
        (90.748, 12.591, (1.497, 81.61)),
        (-23.69, 0.8, (2.001, 29.13)),
        (-29.753, d24, None),
        (-114.286, 4.849, (1.92286, 20.88)),  # 25
        (-31.961, 0.8, (1.74077, 27.76)),
        (34.568, d27, None),
        (45.204, 6.744, (1.92286, 20.88)),
        (-1645.879, 1.112, None),
        (69.37, 1.201, (1.85478, 24.8)),  # 30
        (20.03, 11.09, (1.59282, 68.62)),
        (246.231, 3.908, None),
        (-50.354, 0.8, (1.69895, 30.05)),
        (0.0, d34, None),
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
