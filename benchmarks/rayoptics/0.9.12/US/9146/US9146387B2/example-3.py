"""US9146387B2/example-3: zoom lens, 13 elements, 2.57 to 128 mm, f/1.85 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d14, d15, d21, d24
    1: (2.57, 1.85, 0.6, 38.4, 14.63, 5.66, 5.09),
    2: (45.55, 4.62, 34.56, 2.53, 5.28, 8.18, 14.32),
    3: (128.0, 5.0, 39.25, 1.26, 1.5, 16.46, 6.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.699625, 3.89767e-06, 3.50418e-07, -9.73835e-09),
    17: (-7457500.0, 2.74544e-05, 3.27957e-09, -7.76768e-09),
    22: (-0.854658, -2.48572e-06, 6.34107e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d15, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (98.884, 1.5, (1.84666, 23.9)),  # 1
        (47.617, 5.23, (1.497, 81.5)),
        (1093.952, 0.15, None),
        (47.934, 4.17, (1.497, 81.5)),
        (430.541, 0.15, None),  # 5
        (42.351, 2.31, (1.83481, 42.7)),
        (79.392, d7, None),
        (72.341, 0.6, (2.001, 29.1)),
        (7.229, 3.91, None),
        (-21.513, 0.5, (1.883, 40.8)),  # 10
        (31.807, 0.34, None),
        (17.136, 2.0, (2.10205, 16.8)),
        (-48.77, 0.5, (2.001, 29.1)),
        (58.817, d14, None),
        (0.0, d15, None),  # 15: stop
        (12.491, 2.91, (1.58313, 59.4)),
        (4585.482, 5.47, None),
        (39.759, 0.6, (2.001, 29.1)),
        (12.083, 0.35, None),
        (17.757, 2.7, (1.59522, 67.7)),  # 20
        (-61.519, d21, None),
        (16.12, 3.12, (1.59201, 67)),
        (-19.039, 0.5, (1.92286, 18.9)),
        (-28.276, d24, None),
        (0.0, 1.85, (1.51633, 64.1)),  # 25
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
print(json.dumps(out))
