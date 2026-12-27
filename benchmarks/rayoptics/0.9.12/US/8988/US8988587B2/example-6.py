"""US8988587B2/example-6: zoom lens, 9 elements, 2.4 to 9.59 mm, f/1.24 to 2.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d9, d13, d17
    1: (2.4, 1.24, 26.01, 11.18, 1.49, 1.5),
    2: (3.31, 1.39, 15.16, 9.87, 1.51, 2.79),
    3: (9.59, 2.37, 3.06, 1.14, 2.03, 10.99),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    10: (-9.32495, -5.41955e-06, 0.0, -1.08957e-06, 0.0, 8.95206e-09),
    11: (-850.367, -1.00726e-05, 0.0, -7.76262e-07, 0.0, 8.00511e-09),
}  # fmt: skip


def rows(d8, d9, d13, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.906, 1.05, (1.883, 40.8)),  # 1
        (12.484, 6.71, None),
        (-123.365, 0.95, (1.883, 40.8)),
        (12.647, 2.71, None),
        (38.148, 0.75, (1.83481, 42.7)),  # 5
        (17.091, 0.87, None),
        (17.596, 2.75, (1.95906, 17.5)),
        (58.047, d8, None),
        (0.0, d9, None),  # 9: stop
        (17.85, 2.06, (1.75501, 51.2)),  # 10
        (110.345, 0.23, None),
        (12.368, 3.93, (1.62041, 60.3)),
        (-33.898, d13, None),
        (15.259, 0.6, (1.95906, 17.5)),
        (6.7, 1.55, None),  # 15
        (13.445, 1.91, (1.54814, 45.8)),
        (-27.509, d17, None),
        (-14.227, 0.65, (1.84666, 23.9)),
        (-13.556, 1.23, None),
        (0.0, 2.24, (1.51633, 64.1)),  # 20
        (0.0, 3.66, None),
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
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
print(json.dumps(out))
