"""US9866758B2/example-1: zoom lens, 14 elements, 3.71 to 210 mm, f/3.5 to 7.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d14, d21, d23, d26
    1: (3.71, 3.5, 0.75, 29.71, 16.6, 2.85, 2.98, 8.69),
    2: (10.68, 4.5, 5.98, 6.82, 10.12, 3.9, 10.88, 15.58),
    3: (210.0, 7.07, 69.14, 1.19, 0.36, 10.94, 24.29, 8.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 7.20275e-05, -8.26748e-08, 5.62097e-09),
    9: (0.0, 4.04869e-05, 4.3625e-07, -3.95438e-09),
    15: (-0.927507, -2.01895e-05, 1.46446e-06, -2.74389e-08),
    16: (0.0, -8.95624e-07, 1.40143e-06, -3.17865e-08),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (99.088, 1.45, (1.91082, 35.3)),  # 1
        (54.874, 5.15, (1.497, 81.5)),
        (-211.867, 0.05, None),
        (46.621, 3.5, (1.497, 81.5)),
        (149.51, d5, None),  # 5
        (582.612, 0.75, (1.883, 40.8)),
        (8.659, 3.6, None),
        (89.598, 0.6, (1.85135, 40.1)),
        (22.291, 2.07, None),
        (-48.321, 0.6, (2.001, 29.1)),  # 10
        (48.321, 0.1, None),
        (22.071, 2.3, (1.95906, 17.5)),
        (-83.22, d13, None),
        (0.0, d14, None),  # 14: stop
        (9.687, 2.65, (1.55332, 71.7)),  # 15
        (-51.163, 1.88, None),
        (26.149, 0.6, (1.804, 46.6)),
        (10.189, 0.41, None),
        (14.465, 0.6, (2.001, 29.1)),
        (9.521, 2.65, (1.497, 81.5)),  # 20
        (-32.633, d21, None),
        (45.644, 0.7, (1.48749, 70.2)),
        (16.453, d23, None),
        (22.569, 2.1, (1.883, 40.8)),
        (-26.062, 0.5, (2.00069, 25.5)),  # 25
        (280.702, d26, None),
        (0.0, 0.8, (1.51633, 64.1)),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
print(json.dumps(out))
