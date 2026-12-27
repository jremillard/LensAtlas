"""US12276778B2/example-7: zoom lens, 19 elements, 25.755 to 48.499 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d8, d13, d19, d24, d27
    1: (25.755, 2.06, 13.951, 13.616, 1.0, 7.359, 0.995, 2.695),
    2: (35.344, 2.06, 7.074, 7.995, 9.974, 4.196, 2.328, 8.077),
    3: (48.499, 2.06, 3.622, 1.0, 18.619, 1.0, 4.228, 15.813),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.89114e-06, -7.62216e-09, 2.19032e-11, -3.03917e-14, 1.48874e-17),
    4: (0.0, -3.32251e-06, -1.13576e-08, 2.0925e-11, -2.89821e-14, 6.8409e-18),
    20: (0.0, -5.19503e-06, 1.23791e-08, -6.41621e-12, 2.20603e-14, 1.49674e-16),
    21: (0.0, 5.717e-06, 6.43525e-09, 3.17122e-11, -1.03244e-13, 3.71157e-16),
    33: (0.0, -2.55132e-06, 1.92557e-08, -1.43013e-10, 4.789e-13, -5.95364e-16),
}  # fmt: skip


def rows(d6, d8, d13, d19, d24, d27):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (176.082, 2.0, (1.6968, 55.46)),  # 1
        (30.526, 7.42, None),
        (193.559, 1.5, (1.59201, 67.02)),
        (33.175, 2.001, None),
        (52.125, 3.911, (1.92119, 23.96)),  # 5
        (125.412, d6, None),
        (69.678, 2.742, (1.72916, 54.67)),
        (218.115, d8, None),
        (92.784, 5.196, (1.497, 81.61)),
        (-62.201, 1.5, (1.85478, 24.8)),  # 10
        (382.434, 0.2, None),
        (62.47, 5.384, (1.72916, 54.67)),
        (-101.865, d13, None),
        (0.0, 2.503, None),  # 14: stop
        (-72.562, 2.217, (1.92286, 20.88)),  # 15
        (-48.087, 0.8, (1.755, 52.32)),
        (333.518, 4.325, None),
        (-29.488, 0.8, (1.6968, 55.46)),
        (-85.77, d19, None),
        (79.738, 6.975, (1.76802, 49.24)),  # 20
        (-42.17, 0.2, None),
        (86.6, 12.791, (1.497, 81.61)),
        (-23.814, 0.8, (2.001, 29.13)),
        (-29.753, d24, None),
        (-134.967, 4.783, (1.92286, 20.88)),  # 25
        (-33.413, 0.8, (1.74077, 27.76)),
        (33.277, d27, None),
        (40.878, 7.183, (1.92286, 20.88)),
        (-1155.712, 0.2, None),
        (129.986, 0.8, (1.85478, 24.8)),  # 30
        (19.937, 11.583, (1.59282, 68.62)),
        (2651.06, 3.972, None),
        (-45.737, 0.8, (1.69895, 30.05)),
        (-451.93, 13.5, None),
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
