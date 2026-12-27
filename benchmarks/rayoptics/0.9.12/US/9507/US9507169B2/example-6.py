"""US9507169B2/example-6: zoom lens, 13 elements, 72.09 to 203.44 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d10, d18, d20, d24
    1: (72.09, 4.12, 1.5, 18.348, 14.206, 16.111, 20.064),
    2: (119.95, 4.12, 60.687, 14.591, 9.26, 21.056, 17.07),
    3: (203.44, 4.12, 90.512, 1.5, 2.52, 27.796, 17.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -2.0038e-05, -1.9478e-08, -5.8966e-11, -3.9986e-13),
    18: (0.0, 7.8153e-06, -2.657e-08, -5.1167e-11, -4.4465e-13),
}  # fmt: skip


def rows(d5, d10, d18, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (142.791, 2.944, (1.5168, 64.2)),  # 1
        (422.646, 0.2, None),
        (112.717, 1.5, (1.7234, 37.99)),
        (61.198, 6.903, (1.497, 81.61)),
        (-582.03, d5, None),  # 5
        (612.697, 1.0, (1.834, 37.35)),
        (17.343, 3.86, (1.8467, 23.78)),
        (56.582, 1.848, None),
        (-64.509, 1.0, (1.8061, 33.27)),
        (-1770.5, d10, None),  # 10
        (26.284, 3.431, (1.9037, 31.31)),
        (80.671, 2.315, None),
        (0.0, 1.008, None),  # 13: stop
        (28.098, 4.571, (1.497, 81.61)),
        (-51.823, 1.0, (1.9037, 31.31)),  # 15
        (23.344, 2.231, None),
        (23.639, 5.051, (1.4971, 81.56)),
        (-32.122, d18, None),
        (97.955, 1.0, (1.497, 81.61)),
        (24.498, d20, None),  # 20
        (-76.135, 2.347, (1.8467, 23.78)),
        (-34.676, 9.743, None),
        (-27.107, 1.0, (1.4875, 70.44)),
        (-766.41, d24, None),
        (0.0, 2.0, (1.5168, 64.2)),  # 25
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
