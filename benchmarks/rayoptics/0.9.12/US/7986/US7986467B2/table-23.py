"""US7986467B2/table-23: zoom lens, 6 elements, 3.71 to 10.57 mm, f/2.86 to 5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d8, d12, d14
    1: (3.71, 2.86, 1.1, 6.85, 2.5, 2.05),
    2: (6.25, 3.88, 2.38, 3.15, 5.5, 1.47),
    3: (10.57, 5.61, 1.1, 0.6, 9.8, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.337e-04, -1.094e-06, 1.1716e-07, 0.0),
    6: (0.0, -5.016e-04, -1.391e-05, 5.084e-06, -3.015e-07),
    7: (0.0, 4.775e-04, 5.5507e-06, 8.7853e-07, -3.371e-07),
    9: (0.0, -3.421e-03, -1.053e-04, -5.187e-05, -6.734e-06),
    10: (0.0, 7.981e-03, -8.935e-04, 8.4e-06, 0.0),
    12: (0.0, -4.742e-03, 1.034e-03, 8.935e-04, -3.4e-04),
    14: (0.0, 6.353e-03, 2.295e-04, -5.449e-05, 4.857e-06),
}  # fmt: skip


def rows(d6, d8, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-135.455, 0.6, (1.834, 37.3)),  # 1: stop
        (7.251, 1.21, None),
        (0.0, 5.5, (1.834, 37.3)),
        (0.0, 0.2, None),
        (17.82, 1.3, (1.583, 30)),  # 5
        (-10.811, d6, None),
        (-8.952, 0.5, (1.53, 55.8)),
        (17.473, d8, None),
        (3.182, 1.51, (1.583, 59.5)),
        (-5.478, 0.38, None),  # 10
        (11.833, 1.4, (1.821, 24.1)),
        (2.424, d12, None),
        (-7.537, 1.2, (1.53, 55.8)),
        (-3.384, d14, None),
        (0.0, 0.5, (1.517, 64.2)),  # 15
        (0.0, 0.5, None),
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
