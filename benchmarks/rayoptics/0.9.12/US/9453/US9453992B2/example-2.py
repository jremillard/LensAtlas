"""US9453992B2/example-2: zoom lens, 17 elements, 3.81 to 315.64 mm, f/3.3 to 7.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d9, d17, d18, d25, d28, d31
    1: (3.81, 3.3, 0.75, 31.12, 15.93, 2.96, 3.96, 9.47),
    2: (34.27, 4.99, 38.9, 8.27, 1.78, 3.01, 5.24, 26.88),
    3: (315.64, 7.5, 61.24, -0.0, 0.28, 0.94, 30.74, 2.11),
}

ASPHERES = {  # surface: K, A4, A6
    19: (-2.96314, 2.23947e-04, 3.38003e-06),
    20: (0.0, 1.01382e-04, 4.61135e-06),
}  # fmt: skip


def rows(d9, d17, d18, d25, d28, d31):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (101.242, 1.45, (1.883, 40.8)),  # 1
        (52.632, 5.67, (1.43875, 94.9)),
        (374.978, 0.05, None),
        (60.709, 3.5, (1.43875, 94.9)),
        (188.403, 0.05, None),  # 5
        (70.616, 3.25, (1.43875, 94.9)),
        (292.126, 0.0, None),
        (66.665, 2.95, (1.43875, 94.9)),
        (194.81, d9, None),
        (121.114, 0.75, (1.883, 40.8)),  # 10
        (8.146, 3.86, None),
        (70.807, 0.6, (1.804, 46.6)),
        (18.799, 1.91, None),
        (-34.232, 0.6, (1.91082, 35.3)),
        (62.307, 0.1, None),  # 15
        (20.409, 1.95, (1.95906, 17.5)),
        (-211.617, d17, None),
        (0.0, d18, None),  # 18: stop
        (11.062, 2.1, (1.55332, 71.7)),
        (-221.352, 1.86, None),  # 20
        (14.687, 0.6, (1.804, 46.6)),
        (10.71, 0.51, None),
        (20.607, 0.6, (2.0033, 28.3)),
        (12.223, 2.25, (1.497, 81.5)),
        (-18.378, d25, None),  # 25
        (95.421, 0.5, (1.7859, 44.2)),
        (11.0, 1.15, (1.69895, 30.1)),
        (16.611, d28, None),
        (20.587, 2.15, (1.51823, 58.9)),
        (-17.475, 0.5, (2.00069, 25.5)),  # 30
        (-25.57, d31, None),
        (0.0, 0.8, (1.51633, 64.1)),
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
print(json.dumps(out))
