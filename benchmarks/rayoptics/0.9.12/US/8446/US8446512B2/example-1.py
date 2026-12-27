"""US8446512B2/example-1: zoom lens, 9 elements, 14.47 to 41.64 mm, f/3.96 to 6.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d11, d15
    1: (14.47, 3.96, 23.22, 1.76, 3.89),
    2: (30.38, 5.68, 5.8, 9.73, 8.68),
    3: (41.64, 6.83, 1.23, 15.69, 10.45),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -3.38982e-06, -8.51671e-08, 0.0),
    11: (-1.0, 2.83295e-04, 2.1951e-06, 8.22825e-08),
    13: (-1.0, -3.63119e-06, 0.0, 0.0),
    14: (-1.0, -3.68022e-05, -5.53193e-08, 0.0),
    17: (-1.387, -3.5981e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.0, 1.0, (1.883, 40.76)),  # 1
        (12.208, 4.9, None),
        (-64.338, 1.0, (1.52542, 55.78)),
        (29.279, 0.29, None),
        (20.083, 3.03, (1.84666, 23.78)),  # 5
        (74.737, d6, None),
        (0.0, 1.18, None),  # 7: stop
        (11.101, 2.67, (1.834, 37.16)),
        (239.15, 2.87, (1.7847, 26.29)),
        (8.0, 4.76, (1.59201, 67.02)),  # 10
        (174.731, d11, None),
        (62.548, 1.0, (1.52542, 55.78)),
        (19.677, 2.1, None),
        (-29.389, 1.0, (1.52542, 55.78)),
        (-60.0, d15, None),  # 15
        (165.536, 4.01, (1.52542, 55.78)),
        (-25.234, 12.64, None),
        (0.0, 2.66, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
