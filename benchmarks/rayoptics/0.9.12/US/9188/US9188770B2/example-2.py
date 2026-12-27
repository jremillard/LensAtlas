"""US9188770B2/example-2: zoom lens, 12 elements, 6.07 to 63.12 mm, f/2.83 to 2.84. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d21, d23
    1: (6.07, 2.83, 1.0, 22.02, 1.24, 3.54, 6.66),
    2: (19.63, 2.84, 13.85, 7.85, 6.79, 4.79, 3.9),
    3: (63.12, 2.84, 26.11, 1.62, 7.84, 8.4, 1.66),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.1392e-05, -2.03573e-07, 0.0),
    13: (0.0, -8.31293e-05, 5.94132e-07, 0.0),
    14: (0.0, 1.87727e-04, 2.01285e-07, 0.0),
    21: (0.0, 1.93076e-05, 0.0, 0.0),
    23: (0.0, 3.46753e-05, -1.5735e-06, 5.6045e-09),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.307, 1.0, (1.84666, 23.78)),  # 1
        (30.737, 4.28, (1.497, 81.54)),
        (-401.369, 0.18, None),
        (26.342, 2.83, (1.497, 81.54)),
        (65.92, d5, None),  # 5
        (116.602, 0.4, (1.883, 40.76)),
        (8.895, 3.15, None),
        (-12.156, 0.4, (1.7725, 49.6)),
        (36.438, 0.25, None),
        (24.562, 1.21, (2.103, 18.05)),  # 10
        (-110.435, d11, None),
        (0.0, 0.66, None),  # 12: stop
        (11.124, 3.08, (1.72903, 54.04)),
        (-32.464, 0.12, None),
        (18.451, 1.81, (1.51633, 64.14)),  # 15
        (45.329, 0.71, (1.84666, 23.78)),
        (9.344, 1.14, None),
        (21.264, 3.34, (1.497, 81.54)),
        (-11.666, d19, None),
        (-226.2, 0.4, (1.53071, 55.6)),  # 20
        (8.496, d21, None),
        (21.305, 2.4, (1.53071, 55.6)),
        (-19.973, d23, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
