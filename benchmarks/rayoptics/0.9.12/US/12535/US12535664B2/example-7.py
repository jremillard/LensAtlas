"""US12535664B2/example-7: zoom lens, 25 elements, 22.6 to 82.99 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, d9, d16, d22, d25, d35, d37, d39, d44
    1: (22.6, 2.9, 0.8, 40.4, 3.25, 22.69, 2.5, 10.6, 4.31, 11.83),
    2: (43.42, 2.9, 14.07, 19.9, 5.48, 12.25, 1.19, 8.52, 8.53, 26.43),
    3: (82.99, 2.9, 30.07, 3.0, 5.28, 0.8, 2.4, 5.72, 26.79, 22.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 3.09065e-06, 8.97341e-10, 3.15334e-13, 0.0),
    33: (0.0, -8.20701e-06, -3.56263e-09, 1.99134e-12, 0.0),
    38: (0.0, 1.50567e-06, 6.57547e-09, -6.1531e-12, 5.36338e-15),
}  # fmt: skip


def rows(d9, d16, d22, d25, d35, d37, d39, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-110.0, 1.5, (1.816, 46.6)),  # 1
        (110.0, 3.07, None),
        (493.334, 1.8, (1.804, 46.5)),
        (70.906, 9.8, (1.59522, 67.7)),
        (-169.964, 0.15, None),  # 5
        (196.64, 4.95, (1.72916, 54.7)),
        (-211.777, 0.15, None),
        (79.76, 7.13, (1.72916, 54.7)),
        (-184.077, d9, None),
        (354.643, 1.2, (1.883, 40.8)),  # 10
        (27.676, 4.91, None),
        (2967.414, 1.0, (1.53775, 74.7)),
        (53.35, 3.57, None),
        (-80.75, 1.0, (1.43875, 94.7)),
        (37.143, 3.88, (1.85025, 30.1)),  # 15
        (344.923, d16, None),
        (0.0, 1.0, None),  # 17: stop
        (72.562, 2.66, (1.84666, 23.9)),
        (372.885, 0.6, None),
        (57.431, 1.2, (1.95375, 32.3)),  # 20
        (35.76, 7.09, (1.51742, 52.4)),
        (-85.235, d22, None),
        (-43.596, 0.05, (1.59022, 30.1)),
        (-46.839, 1.2, (1.618, 63.4)),
        (-190.441, d25, None),  # 25
        (239.146, 8.65, (1.497, 81.5)),
        (-25.927, 1.19, (1.8515, 40.8)),
        (-4745.541, 0.15, None),
        (49.22, 8.85, (1.497, 81.5)),
        (-81.928, 0.15, None),  # 30
        (43.459, 9.11, (1.43875, 94.7)),
        (-90.43, 1.06, None),
        (93.586, 2.4, (1.854, 40.4)),
        (39.08, 9.51, (1.618, 63.4)),
        (-59.538, d35, None),  # 35
        (162.663, 1.2, (1.7725, 49.6)),
        (26.85, d37, None),
        (44.357, 3.99, (1.58913, 61.1)),
        (66.856, d39, None),
        (243.719, 8.35, (1.8081, 22.8)),  # 40
        (-33.555, 1.5, (1.497, 81.5)),
        (466.937, 4.35, None),
        (-38.492, 1.5, (1.92286, 20.9)),
        (-130.591, d44, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
