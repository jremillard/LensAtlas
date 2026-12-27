"""US8988587B2/example-2: zoom lens, 9 elements, 2.41 to 9.6 mm, f/1.24 to 2.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d9, d13, d17
    1: (2.41, 1.24, 30.23, 10.76, 1.49, 1.6),
    2: (3.33, 1.38, 17.97, 9.5, 1.45, 2.89),
    3: (9.6, 2.33, 3.06, 1.18, 1.57, 11.09),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    10: (-9.27315, -4.34075e-06, 0.0, -8.7218e-07, 0.0, 7.00209e-09),
    11: (-688.396, -3.59278e-06, 0.0, -6.86524e-07, 0.0, 6.89071e-09),
}  # fmt: skip


def rows(d8, d9, d13, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.014, 1.05, (1.883, 40.8)),  # 1
        (15.231, 3.29, None),
        (46.04, 0.95, (1.883, 40.8)),
        (10.976, 4.31, None),
        (98.784, 0.75, (1.834, 37.2)),  # 5
        (17.217, 1.47, None),
        (17.88, 2.65, (1.95906, 17.5)),
        (54.904, d8, None),
        (0.0, d9, None),  # 9: stop
        (18.858, 2.01, (1.75501, 51.2)),  # 10
        (125.396, 0.23, None),
        (11.87, 3.46, (1.63854, 55.4)),
        (-44.791, d13, None),
        (16.624, 0.6, (1.95906, 17.5)),
        (7.181, 1.55, None),  # 15
        (24.543, 1.71, (1.57099, 50.8)),
        (-18.011, d17, None),
        (-33.795, 0.74, (1.54814, 45.8)),
        (-24.92, 1.25, None),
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
