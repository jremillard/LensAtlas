"""US9423599B2/example-3: zoom lens, 8 elements, 1 to 1.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 151.121
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d8, d16, d18; F/4 is assumed, no result depends on it
    1: (1.0, 4.0, 1.331, 1.263, 0.12, 1.542, -0.000294),
    2: (1.28, 4.0, 0.7, 1.181, 0.226, 1.745, -0.000107),
    3: (1.5, 4.0, 0.406, 1.087, 0.33, 1.861, -0.000356),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    1: (1.54049, 4.75727e-01, -1.99969e-01, -5.38928e-02, -7.86746e-01, 4.49106e+00, -1.00058e+01, 1.07652e+01, -3.89912e+00, -2.49846e+00, 2.09963e+00, 6.82327e-01, -1.08338e+00, 2.9481e-01),
    2: (8.64671, 5.12733e-01, -6.04845e-01, 1.5721e+00, -4.27439e+00, 8.10877e+00, -7.61819e+00, -1.4115e+00, 7.04929e+00, 5.9735e+00, -2.5323e+01, 2.72182e+01, -1.37199e+01, 2.83986e+00),
}  # fmt: skip


def rows(d4, d6, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-2.279, 0.213, (1.491, 57.58)),  # 1: stop
        (-3.503, 0.391, None),
        (-5.351, 0.072, (1.5182, 58.9)),
        (1.174, d4, None),
        (5.397, 0.2, (1.8061, 33.27)),  # 5
        (-5.715, d6, None),
        (1.529, 0.474, (1.6031, 60.64)),
        (-2.683, d8, None),
        (-2.12, 0.427, (1.8052, 25.42)),
        (1.402, 0.035, None),  # 10
        (3.351, 0.235, (1.7725, 49.6)),
        (-1.535, 0.036, None),
        (-0.961, 0.051, (1.5174, 52.43)),
        (-6.085, 0.045, None),
        (7.437, 0.151, (1.804, 46.57)),  # 15
        (-1.616, d16, None),
        (0.0, 0.045, (1.4875, 70.23)),
        (0.0, d18, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = OBJECT_DISTANCE
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
