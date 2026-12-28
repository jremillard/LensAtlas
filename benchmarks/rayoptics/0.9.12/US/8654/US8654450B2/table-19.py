"""US8654450B2/table-19: zoom lens, 9 elements, 3.8 to 19 mm, f/1.8 to 2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d17, d21
    1: (3.8, 1.8, 0.65, 12.9284, 5.0638, 3.1464),
    2: (11.4, 2.5142, 9.1709, 4.4075, 2.2871, 5.9231),
    3: (19.0, 2.7181, 12.4784, 1.1, 1.5, 6.7102),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.229, -1.8796e-05, -1.7095e-07, 1.6655e-09, -1.448e-12),
    21: (10.0, 4.2222e-03, 3.1092e-04, -1.9492e-05, 9.8502e-06),
}  # fmt: skip


def rows(d8, d13, d17, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.9203, 0.65, (1.8467, 23.7848)),  # 1
        (9.166, 2.8267, None),
        (0.0, 5.5, (1.9229, 20.8804)),
        (0.0, 0.0, None),
        (0.0, 5.5, (1.9229, 20.8804)),  # 5
        (0.0, 0.1, None),
        (19.9057, 2.6445, (1.6226, 58.164)),
        (-15.8959, d8, None),
        (-19.5232, 0.65, (1.883, 40.8054)),
        (11.0072, 0.8189, None),  # 10
        (-101.3319, 0.65, (1.618, 63.3959)),
        (6.8637, 1.5465, (1.9229, 20.8804)),
        (18.8729, d13, None),
        (0.0, 0.35, None),  # 14: stop
        (8.7188, 2.662, (1.6584, 50.8546)),  # 15
        (-8.2818, 0.8, (1.9108, 35.25)),
        (-5629.9446, d17, None),
        (4.2746, 3.0969, (1.6063, 63.711)),
        (-49.8266, 0.796, None),
        (-12.1926, 0.8627, (1.817, 24.2)),  # 20
        (13.4082, d21, None),
        (0.0, 2.12, (1.5168, 64.1983)),
        (0.0, 1.6372, None),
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
