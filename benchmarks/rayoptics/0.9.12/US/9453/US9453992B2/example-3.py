"""US9453992B2/example-3: zoom lens, 16 elements, 3.71 to 315 mm, f/3.3 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d16, d23, d26, d29
    1: (3.71, 3.3, 0.75, 36.9, 11.58, 3.0, 4.41, 8.99),
    2: (19.6, 4.99, 41.97, 3.95, 10.25, 6.36, 12.27, 17.78),
    3: (315.0, 8.0, 103.24, 1.0, 0.29, 10.86, 38.08, 17.29),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-2.39707, 1.46877e-04, -1.24058e-06),
    18: (0.0, 9.15367e-05, -1.07874e-06),
}  # fmt: skip


def rows(d7, d15, d16, d23, d26, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (123.261, 1.45, (1.883, 40.8)),  # 1
        (70.266, 4.45, (1.43875, 94.9)),
        (323.503, 0.05, None),
        (85.0, 3.3, (1.43875, 94.9)),
        (451.917, 0.05, None),  # 5
        (77.578, 3.25, (1.43875, 94.9)),
        (322.152, d7, None),
        (33.039, 0.75, (1.883, 40.8)),
        (7.648, 4.96, None),
        (104.62, 0.6, (1.804, 46.6)),  # 10
        (24.478, 1.66, None),
        (-32.563, 0.6, (1.91082, 35.3)),
        (39.969, 0.1, None),
        (20.348, 1.95, (1.95906, 17.5)),
        (-219.764, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (11.694, 2.9, (1.55332, 71.7)),
        (99.313, 1.02, None),
        (14.578, 0.6, (1.804, 46.6)),
        (11.235, 0.53, None),  # 20
        (16.8, 0.6, (2.0033, 28.3)),
        (10.614, 3.45, (1.497, 81.5)),
        (-15.621, d23, None),
        (779.306, 0.5, (1.7859, 44.2)),
        (11.0, 1.25, (1.69895, 30.1)),  # 25
        (21.325, d26, None),
        (26.198, 3.5, (1.51823, 58.9)),
        (-16.763, 0.5, (2.00069, 25.5)),
        (-25.878, d29, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 30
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))
