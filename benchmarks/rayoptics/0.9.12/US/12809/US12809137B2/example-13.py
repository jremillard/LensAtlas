"""US12809137B2/example-13: zoom lens, 10 elements, 12.86 to 24.44 mm, f/5.16 to 6.87. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d15, d17, d19
    1: (12.86, 5.16, 17.6, 1.19, 10.53, 13.92),
    2: (18.19, 5.95, 7.54, 2.22, 12.81, 15.61),
    3: (24.44, 6.87, 1.19, 3.76, 5.62, 26.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.1974923e-04, -1.1184244e-06, 3.4939609e-09, 0.0),
    4: (0.0, 1.0065031e-04, -5.4455344e-07, -2.1617484e-08, 3.0446393e-11),
    5: (0.0, -6.7253122e-05, -1.3729278e-06, 1.0758193e-09, -5.7244838e-12),
    6: (0.0, -1.0648038e-04, -1.4050329e-06, 1.1420789e-08, -5.2707175e-11),
    7: (0.0, -2.7876711e-04, 3.8709538e-08, -6.4462637e-08, -1.5535226e-09),
    8: (0.0, -1.8924951e-04, -3.9396139e-08, -2.6355724e-08, -1.7688698e-09),
    14: (0.0, -2.3857464e-05, 4.9126277e-08, 3.7660767e-08, -1.0355652e-09),
    15: (0.0, 1.3158512e-04, 1.153465e-06, 2.5538765e-08, -5.7863146e-10),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.4976, 0.947, (1.48749, 70.24)),  # 1
        (12.5, 5.2567, None),
        (57.842, 1.2831, (1.53409, 55.87)),
        (10.2605, 6.2241, None),
        (43.0964, 3.0937, (1.66121, 20.35)),  # 5
        (129.4942, d6, None),
        (-29.9826, 2.0002, (1.497, 81.54)),
        (-13.1221, 6.236, None),
        (0.0, 2.7836, None),  # 9: stop
        (10.9139, 3.76, (1.43875, 94.66)),  # 10
        (-8.7511, 0.4732, (1.883, 39.22)),
        (29.0559, 2.7601, (1.60342, 38.03)),
        (-9.8636, 2.6764, None),
        (33.8392, 0.7501, (1.53409, 55.87)),
        (125.7765, d15, None),  # 15
        (53.1115, 0.49, (1.77535, 50.31)),
        (15.3592, d17, None),
        (-18.412, 0.9998, (1.48749, 70.24)),
        (-21.3727, d19, None),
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
