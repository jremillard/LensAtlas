"""US9453992B2/example-4: zoom lens, 16 elements, 3.71 to 315 mm, f/3.3 to 7.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d16, d26, d29
    1: (3.71, 3.3, 0.75, 31.13, 12.18, 4.47, 8.53),
    2: (15.15, 4.99, 16.91, 10.06, 1.5, 11.16, 23.18),
    3: (315.0, 7.5, 69.67, 0.3, 0.3, 38.33, 6.5),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-3.72856, 2.42049e-04, -3.92848e-06),
    18: (0.0, 3.47054e-05, -2.32073e-06),
}  # fmt: skip


def rows(d7, d15, d16, d26, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.073, 1.45, (1.91082, 35.3)),  # 1
        (56.672, 5.5, (1.497, 81.5)),
        (1441.561, 0.05, None),
        (57.631, 3.9, (1.43875, 94.9)),
        (236.5, 0.05, None),  # 5
        (71.936, 3.0, (1.497, 81.5)),
        (194.066, d7, None),
        (187.88, 0.75, (1.883, 40.8)),
        (8.024, 3.96, None),
        (106.399, 0.6, (1.804, 46.6)),  # 10
        (20.589, 1.82, None),
        (-37.45, 0.6, (1.91082, 35.3)),
        (52.631, 0.1, None),
        (20.058, 2.0, (1.95906, 17.5)),
        (-186.477, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (10.985, 2.75, (1.55332, 71.7)),
        (-288.356, 1.74, None),
        (17.201, 0.6, (1.804, 46.6)),
        (10.727, 0.33, None),  # 20
        (15.506, 0.6, (2.0033, 28.3)),
        (10.364, 2.4, (1.497, 81.5)),
        (-16.071, 2.4, None),
        (169.261, 0.5, (1.7859, 44.2)),
        (11.0, 1.05, (1.69895, 30.1)),  # 25
        (19.568, d26, None),
        (20.884, 3.0, (1.51823, 58.9)),
        (-15.203, 0.5, (2.00069, 25.5)),
        (-24.317, d29, None),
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
