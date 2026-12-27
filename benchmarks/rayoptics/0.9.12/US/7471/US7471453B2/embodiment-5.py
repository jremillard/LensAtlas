"""US7471453B2/embodiment-5: zoom lens, 9 elements, 5.83 to 28.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d12, d18, d20, d22; F/4 is assumed, no result depends on it
    1: (5.83, 4.0, 0.8, 28.037, 3.211, 4.2, 1.092412),
    2: (11.59, 4.0, 9.981, 15.627, 6.211, 4.422, 1.054979),
    3: (28.99, 4.0, 17.251, 0.687, 13.852, 4.458, 1.09743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.55e-04, 9.37e-06, -1.24e-07, 5.37e-10),
    10: (0.0, -2.12e-04, 9.18e-06, -8.61e-08, -9.73e-12),
    16: (0.0, -3.65e-04, -1.1e-05, -1.72e-07, 4.51e-09),
    19: (0.0, -5.61e-05, 2.15e-06, -7.85e-08, 1.23e-09),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.342, 1.0, (1.84666, 23.8)),  # 1
        (24.108, 9.041, None),
        (0.0, 21.999, (1.84666, 23.8)),
        (0.0, 0.3, None),
        (26.664, 3.694, (1.72916, 54.7)),  # 5
        (-3977.414, d6, None),
        (20.695, 1.0, (1.8061, 33.3)),
        (8.587, 4.296, None),
        (-32.379, 0.8, (1.66547, 55.2)),
        (15.056, 0.792, None),  # 10
        (14.436, 2.3, (1.84666, 23.8)),
        (80.361, d12, None),  # 12: stop
        (0.0, 0.9, None),
        (7.837, 1.8, (1.72916, 54.7)),
        (78.733, 1.619, None),  # 15
        (9.314, 1.9, (1.66547, 55.2)),
        (3273.257, 0.7, (1.84666, 23.8)),
        (5.67, d18, None),
        (8.483, 2.15, (1.8047, 41)),
        (18.884, d20, None),  # 20
        (0.0, 2.1, (1.5168, 64.2)),
        (0.0, d22, None),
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
