"""US8373933B2/embodiment-2: zoom lens, 15 elements, 18.55 to 28.98 mm, f/1.85 to 2.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d18, d20, d28, d33
    1: (18.55, 1.85, 32.02, 33.58, 2.17, 6.19, 8.94, 1.1099),
    2: (21.99, 2.12, 23.41, 30.24, 6.61, 7.9, 14.81, 1.104),
    3: (28.98, 2.6, 12.51, 21.77, 16.09, 6.93, 25.67, 1.1036),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    7: (4924.37, 2.00194e-05, -4.37081e-08, 8.87604e-11, -1.81134e-13, 0.0),
    8: (0.0, 1.2311e-05, -3.65955e-08, 3.61352e-11, -6.55099e-14, -7.73723e-17),
}  # fmt: skip


def rows(d8, d15, d18, d20, d28, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.239, 2.2, (1.6968, 55.5)),  # 1
        (23.002, 6.56, None),
        (48.303, 1.75, (1.6968, 55.5)),
        (28.497, 7.26, None),
        (-261.631, 1.8, (1.65844, 50.9)),  # 5
        (81.947, 2.32, None),
        (1439.991, 3.6, (1.52996, 55.8)),
        (486.971, d8, None),
        (239.472, 5.95, (1.54814, 45.8)),
        (-45.702, 0.0, None),  # 10
        (0.0, 0.16, None),
        (78.411, 3.37, (1.6727, 32.1)),
        (-608.645, 2.21, None),
        (-57.473, 2.2, (1.65844, 50.9)),
        (-138.642, d15, None),  # 15
        (0.0, 0.44, None),  # 16: stop
        (69.302, 2.57, (1.56384, 60.7)),
        (-80.87, d18, None),
        (35.058, 1.0, (1.72342, 38)),
        (22.105, d20, None),  # 20
        (-21.344, 1.35, (1.84666, 23.8)),
        (42.312, 5.55, (1.497, 81.5)),
        (-26.437, 0.15, None),
        (114.268, 4.0, (1.77071, 23)),
        (-41.575, 1.0, (1.834, 37.2)),  # 25
        (3021.028, 0.46, None),
        (1189.872, 6.47, (1.497, 81.5)),
        (-26.116, d28, None),
        (64.844, 3.5, (1.834, 37.2)),
        (-881.733, 2.52, None),  # 30
        (0.0, 30.0, (1.51633, 64.1)),
        (0.0, 21.0, (1.6968, 55.5)),
        (0.0, d33, None),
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
print(json.dumps(out))
