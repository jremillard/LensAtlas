"""US8964304B2/example-4: zoom lens, 7 elements, 4.52 to 65.5 mm, f/3.18 to 6.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d7, d12, d14
    1: (4.52, 3.18, 1.21, 22.93, 4.62, 5.76),
    2: (7.64, 3.7, 5.01, 13.82, 6.32, 7.0),
    3: (32.11, 5.09, 23.37, 1.81, 9.99, 12.52),
    4: (65.5, 6.17, 31.51, 0.45, 21.46, 5.61),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    4: (0.0, 0.0, 0.0, 0.0, 1.93402e-06, 0.0, -2.15151e-08, 0.0, 7.90288e-11, 0.0, 0.0),
    5: (-0.612339, -2.05229e-04, 5.54156e-04, -1.17294e-04, 5.81813e-06, 0.0, 1.42003e-07, 0.0, -2.59431e-09, 0.0, 9.25837e-11),
    7: (0.509956, 0.0, -1.43755e-04, 0.0, 8.99152e-06, 0.0, -1.48617e-07, 0.0, 0.0, 0.0, 0.0),
    8: (-0.946213, 0.0, -7.91132e-05, 0.0, -2.68622e-05, 0.0, -3.8381e-06, 0.0, -2.25872e-06, 0.0, 0.0),
    9: (0.0, 0.0, -4.11085e-04, 0.0, 2.69388e-05, 0.0, -2.71779e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-3.56709, -1.3086e-04, 2.25243e-04, 0.0, -2.32025e-06, 0.0, 3.13733e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.0, -9.47252e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.468, 0.4, (2.04821, 21.4)),  # 1
        (19.463, 2.96, (1.883, 40.8)),
        (124.274, d3, None),
        (-40.878, 0.3, (1.72903, 54)),
        (5.355, 1.88, None),  # 5
        (7.935, 1.52, (2.00178, 19.3)),
        (10.87, d7, None),
        (4.846, 1.26, (1.55332, 71.7)),
        (-41.513, 0.73, None),
        (5.228, 0.5, (1.92286, 20.9)),  # 10
        (3.593, 0.6, None),
        (0.0, d12, None),  # 12: stop
        (11.302, 1.33, (1.55332, 71.7)),
        (224.664, d14, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 15
        (0.0, 0.52, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
print(json.dumps(out))
