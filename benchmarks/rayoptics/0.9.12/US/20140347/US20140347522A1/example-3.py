"""US20140347522A1/example-3: zoom lens, 22 elements, 14.43 to 145.4 mm, f/3.67 to 5.91. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d6, d15, d28, d32, d34
    1: (14.43, 3.6708, 1.133, 21.7353, 1.4374, 12.1029, 1.03),
    2: (57.85, 5.4085, 24.2823, 5.4909, 6.0872, 7.4531, 19.1189),
    3: (145.4, 5.9148, 41.7003, 1.7, 3.6419, 9.8984, 24.825),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    7: (0.0, 1.19556e-05, -5.12224e-08, 4.21707e-10, 2.89639e-12),
    17: (0.0, -4.81203e-05, -6.04617e-07, 2.40398e-08, -4.15344e-10),
    18: (0.0, 0.000117843, -9.32847e-07, 2.61092e-08, -4.24829e-10),
    21: (0.0, -5.75515e-06, -1.80638e-07, 2.44731e-09, -5.4334e-12),
}  # fmt: skip


def rows(d6, d15, d28, d32, d34):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (109.0553, 1.5, (1.90366, 31.31)),  # 1
        (52.5697, 0.01, (1.56732, 42.84)),
        (52.5697, 5.57, (1.497, 81.61)),
        (-146.2327, 0.2, None),
        (39.5728, 3.97, (1.618, 63.39)),  # 5
        (112.3407, d6, None),
        (79.0234, 0.2, (1.5146, 49.96)),
        (65.0676, 0.9, (1.91082, 35.25)),
        (12.3717, 4.1854, None),
        (-23.873, 0.75, (1.91082, 35.25)),  # 10
        (42.3962, 0.493, None),
        (28.5426, 3.373, (1.92286, 20.88)),
        (-24.6589, 1.015, None),
        (-14.8587, 0.75, (1.7725, 49.62)),
        (-49.5781, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (13.2954, 3.248, (1.58313, 59.46)),
        (-32.0948, 0.2, None),
        (62.5251, 0.62, (1.86188, 42.08)),
        (15.8491, 2.02, None),  # 20
        (61.739, 2.85, (1.58313, 59.46)),
        (-15.2253, 0.01, (1.56732, 42.84)),
        (-15.2253, 0.6, (1.90766, 33.41)),
        (-25.8791, 1.02, None),
        (109.2068, 0.58, (1.91082, 35.25)),  # 25
        (20.0859, 0.01, (1.56732, 42.84)),
        (20.0859, 3.7247, (1.61882, 64.32)),
        (-16.2282, d28, None),
        (51.3428, 1.683, (1.80518, 25.46)),
        (-75.7267, 0.01, (1.56732, 42.84)),  # 30
        (-75.7267, 0.6, (1.8042, 46.5)),
        (15.6073, d32, None),
        (-18.5559, 0.9, (1.80518, 25.46)),
        (-28.5021, d34, None),
        (-152.2485, 2.3543, (1.72916, 54.67)),  # 35
        (-38.5471, 11.0, None),
        (0.0, 4.2, (1.5168, 64.2)),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
