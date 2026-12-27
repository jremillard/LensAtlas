"""US8477230B2/example-4: zoom lens, 7 elements, 6.3 to 30.56 mm, f/2.45 to 6.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, d3, d9, d11, d16
    1: (6.3, 2.45, 15.21, 2.08, 3.08, -0.000274),
    2: (13.67, 3.84, 5.66, 8.83, 2.13, -0.000975),
    3: (30.56, 6.73, 0.3, 20.87, 1.8, -0.012337),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.647, 2.97954e-04, -1.7152e-06, 0.0),
    3: (0.0, 2.90137e-04, 1.96918e-06, 0.0),
    5: (-1.432, 4.58888e-04, 3.5286e-05, -2.75236e-06),
    6: (0.0, 2.27579e-03, -9.27755e-05, 7.10848e-07),
    9: (-0.7, -1.46636e-03, 2.65673e-04, 2.19727e-05),
    11: (-0.64, 1.08288e-03, -2.89123e-05, 4.34085e-07),
}  # fmt: skip


def rows(d3, d9, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10.845, 0.7, (1.52542, 55.78)),  # 1
        (11.22, 0.71, (1.63494, 23.22)),
        (40.344, d3, None),
        (0.0, -0.2, None),  # 4: stop
        (5.421, 1.76, (1.7432, 49.34)),  # 5
        (-10.915, 0.1, None),
        (15.57, 1.0, (1.92286, 18.9)),
        (5.537, 1.5, (1.6935, 53.21)),
        (3.145, d9, None),
        (-48.975, 2.21, (1.52542, 55.78)),  # 10
        (-6.107, d11, None),
        (-10.0, 0.6, (1.52542, 55.78)),
        (-10.0, 0.3, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 15
        (0.0, d16, None),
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
