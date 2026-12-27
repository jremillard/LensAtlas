"""US11796777B2/table-5: zoom lens, 17 elements, 6.758 to 156.051 mm, f/1.65 to 4.99. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d14, d20, d23, d28
    1: (6.7582, 1.6473, 1.1343, 37.5405, 1.0191, 15.3822, 7.5316),
    2: (78.7812, 4.376, 32.167, 6.5078, 14.4315, 5.7863, 3.7152),
    3: (156.0507, 4.99, 37.3748, 1.3, 10.2661, 12.3669, 1.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-8.95414, 2.7674e-05, -1.54642e-06, -4.20318e-09, 2.73149e-10, -1.67631e-12),
    14: (10.0, 8.98462e-05, -1.95127e-06, 2.64909e-09, 1.78506e-10, -1.06947e-12),
    16: (-0.260816, -1.13471e-05, -2.0357e-07, 3.86231e-09, -4.04436e-11, 0.0),
    17: (3.57107, 4.07381e-05, -1.63027e-07, 3.66926e-09, -3.81222e-11, 0.0),
    24: (-1.72992, 1.24755e-05, 6.97558e-08, -5.37426e-09, 1.78788e-10, -1.91639e-12),
    25: (-3.2313, 5.33863e-05, -4.06009e-08, -8.34748e-09, 2.4033e-10, -2.42908e-12),
}  # fmt: skip


def rows(d7, d14, d20, d23, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (137.1778, 1.1, (1.84666, 23.78)),  # 1
        (63.3444, 6.3, (1.497, 81.61)),
        (-545.3327, 0.15, None),
        (55.7604, 5.05, (1.497, 81.61)),
        (946.9574, 0.15, None),  # 5
        (44.758, 3.2, (1.6968, 55.46)),
        (83.8349, d7, None),
        (76.4543, 0.7, (1.91082, 35.25)),
        (13.5628, 4.0584, None),
        (-28.0, 0.7, (1.90043, 37.37)),  # 10
        (19.877, 3.3, (1.98612, 16.48)),
        (-55.8236, 0.7319, None),
        (-24.5384, 0.8, (1.8537, 40.6)),
        (-337.3098, d14, None),
        (0.0, 0.6, None),  # 15: stop
        (25.7945, 3.8, (1.59201, 67.02)),
        (-47.3443, 0.15, None),
        (21.5948, 0.6, (1.92286, 18.9)),
        (15.38, 6.0, (1.437, 95.1)),
        (-21.7919, d20, None),  # 20
        (-50.621, 1.7, (1.95906, 17.47)),
        (-25.0246, 0.6, (1.6968, 55.46)),
        (15.8232, d23, None),
        (20.9644, 4.0, (1.59201, 67.02)),
        (-25.0363, 0.1, None),  # 25
        (439.1565, 0.6, (1.83481, 42.72)),
        (12.2911, 5.95, (1.55032, 75.5)),
        (-17.6631, d28, None),
        (-32.1711, 0.6, (2.00069, 25.46)),
        (-30000.0, 2.0, None),  # 30
        (0.0, 2.4, (1.5168, 64.2)),
        (0.0, 1.6256, None),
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
