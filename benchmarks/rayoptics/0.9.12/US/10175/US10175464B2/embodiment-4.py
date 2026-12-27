"""US10175464B2/embodiment-4: zoom lens, 11 elements, 15.45 to 44.45 mm, f/3.6 to 6.44. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d14, d16, d18, d20
    1: (15.45, 3.6, 25.44, 1.91, 5.48, 3.39, 0.2),
    2: (30.0, 4.96, 6.72, 3.26, 4.13, 15.23, 0.36),
    3: (44.45, 6.44, 1.06, 3.73, 3.66, 28.39, 0.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.55238e-06, -3.21502e-07, 2.74404e-09, -1.64579e-13, -1.00602e-13),
    4: (0.0, -1.69147e-05, -5.06238e-07, 5.40121e-09, -3.32736e-11, 1.48612e-14),
    13: (0.0, -1.66973e-04, 1.77165e-06, 2.6285e-08, 1.82226e-09, 0.0),
    14: (0.0, -1.11256e-05, 4.34942e-06, -6.18787e-08, 3.78756e-09, 0.0),
    17: (0.0, 9.64771e-05, 3.03837e-06, -4.78864e-07, 1.66718e-08, -2.01125e-10),
    18: (0.0, 1.45183e-04, 1.26567e-06, -2.779e-07, 8.50856e-09, -8.78053e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18, d20):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.664, 1.5, (1.83481, 42.7)),  # 1
        (12.627, 7.62, None),
        (-365.132, 2.2, (1.52996, 55.8)),
        (95.712, 0.2, None),
        (34.383, 2.29, (1.92286, 18.9)),  # 5
        (66.275, d6, None),
        (218.891, 1.45, (1.48749, 70.2)),
        (-47.062, 1.0, None),
        (12.284, 3.21, (1.804, 46.6)),
        (-178.97, 0.93, (1.85478, 24.8)),  # 10
        (20.858, 1.75, None),
        (0.0, 1.65, None),  # 12: stop
        (50.981, 1.75, (1.58313, 59.4)),
        (-28.637, d14, None),
        (57.145, 0.7, (1.90043, 37.4)),  # 15
        (15.534, d16, None),
        (-319.094, 1.3, (1.58313, 59.4)),
        (77.888, d18, None),
        (-162.091, 4.34, (1.497, 81.5)),
        (-26.874, d20, None),  # 20
        (-80.347, 1.75, (1.48749, 70.2)),
        (-52.933, 0.2, None),
        (0.0, 10.5, None),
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
    # From surface 22, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[21:-1])
    )
print(json.dumps(out))
