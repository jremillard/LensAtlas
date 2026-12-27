"""US9146387B2/example-2: zoom lens, 12 elements, 3.04 to 135.6 mm, f/1.44 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d14, d15, d19, d22
    1: (3.04, 1.44, 0.62, 28.24, 5.32, 10.07, 5.39),
    2: (41.82, 4.57, 24.37, 4.5, 4.75, 4.61, 11.42),
    3: (135.6, 5.0, 27.61, 1.26, 1.5, 18.26, 1.02),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.679225, -7.55038e-08, 2.57124e-07, 3.13755e-09),
    17: (-19.1606, 8.21049e-05, 0.0, 0.0),
    20: (0.025118, -5.07213e-05, -5.77834e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d15, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.255, 1.5, (2.00069, 25.5)),  # 1
        (45.274, 4.72, (1.497, 81.5)),
        (-211.332, 0.15, None),
        (40.707, 2.82, (1.497, 81.5)),
        (199.92, 0.15, None),  # 5
        (25.419, 2.89, (1.59522, 67.7)),
        (59.842, d7, None),
        (60.407, 0.6, (1.91082, 35.3)),
        (5.254, 3.05, None),
        (-21.068, 0.5, (1.91082, 35.3)),  # 10
        (20.67, 0.1, None),
        (11.126, 1.65, (1.95906, 17.5)),
        (-65.729, 0.5, (1.883, 40.8)),
        (37.254, d14, None),
        (0.0, d15, None),  # 15: stop
        (9.954, 4.63, (1.6935, 53.2)),
        (-49.599, 0.15, None),
        (17.538, 0.6, (2.00069, 25.5)),
        (9.021, d19, None),
        (14.395, 3.39, (1.59201, 67)),  # 20
        (-14.564, 0.5, (1.95906, 17.5)),
        (-21.653, d22, None),
        (0.0, 1.85, (1.51633, 64.1)),
        (0.0, 3.91, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))
