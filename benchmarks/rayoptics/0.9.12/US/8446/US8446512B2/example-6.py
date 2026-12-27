"""US8446512B2/example-6: zoom lens, 6 elements, 14.4 to 41.47 mm, f/4.12 to 6.84. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d9, d11
    1: (14.4, 4.12, 31.14, 3.05, 6.41),
    2: (30.24, 5.81, 9.64, 8.7, 13.65),
    3: (41.47, 6.84, 3.4, 13.8, 14.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.76592e-05, -6.27372e-09, 0.0, 0.0),
    6: (-0.897, 1.96475e-04, 9.79131e-07, -8.27903e-09, 0.0),
    9: (0.0, 3.31794e-04, 9.99366e-06, -1.7886e-07, 1.69952e-08),
    11: (0.0, 4.95674e-05, -1.81708e-06, 1.93822e-08, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-75.501, 0.8, (1.72903, 54.04)),  # 1
        (15.336, 2.48, None),
        (19.653, 3.02, (1.84666, 23.78)),
        (38.0, d4, None),
        (0.0, 1.0, None),  # 5: stop
        (7.951, 3.4, (1.59201, 67.02)),
        (-68.007, 0.1, None),
        (14.373, 1.25, (1.84666, 23.78)),
        (8.17, d9, None),
        (153.275, 0.8, (1.52542, 55.78)),  # 10
        (15.327, d11, None),
        (-134.602, 3.79, (1.72916, 54.68)),
        (-21.712, 14.09, None),
        (0.0, 2.66, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 15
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
