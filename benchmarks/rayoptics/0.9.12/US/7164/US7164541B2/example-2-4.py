"""US7164541B2/example-2-4: zoom lens, 12 elements, 5.8 to 29 mm, f/3.01 to 4.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d11, d19, d23; F/4 is assumed, no result depends on it
    1: (5.8, 3.01, 1.2, 21.48, 8.69, 2.07, 1.635958),
    2: (17.4, 4.0, 17.54, 5.14, 4.6, 5.23, 2.573283),
    3: (29.0, 4.58, 21.68, 1.0, 1.0, 9.18, 2.2161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.12716e-05, -4.73737e-07, 2.32995e-09, -6.6229e-12),
    12: (0.0, -4.0494e-05, 1.08387e-07, 2.10711e-09, -9.71445e-11),
    19: (0.0, 2.66425e-04, 2.83525e-06, 6.42161e-09, 1.40725e-10),
    20: (0.0, -5.64236e-05, -2.46282e-07, -1.02479e-08, -1.58903e-10),
}  # fmt: skip


def rows(d5, d10, d11, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (120.0, 1.4, (1.84666, 23.78)),  # 1
        (47.947, 4.0, (1.7725, 49.62)),
        (777.812, 0.1, None),
        (28.848, 3.43, (1.62041, 60.34)),
        (76.889, d5, None),  # 5
        (-482.65, 1.0, (1.72342, 37.99)),
        (8.112, 5.7, None),
        (-14.212, 1.32, (1.5168, 64.2)),
        (17.367, 3.37, (1.7552, 27.53)),
        (-37.226, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (11.729, 3.15, (1.744, 44.9)),
        (1830.0, 0.15, None),
        (23.741, 0.8, (1.7495, 35.04)),
        (10.996, 6.0, (1.48749, 70.44)),  # 15
        (-11.275, 0.8, (1.69895, 30.05)),
        (11.275, 0.78, None),
        (9.792, 4.5, (1.60311, 60.69)),
        (-41.24, d19, None),
        (24.847, 2.0, (1.7552, 27.53)),  # 20
        (30.0, 3.16, None),
        (0.0, 3.26, (1.5168, 64.2)),
        (0.0, d23, None),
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
