"""US8068289B2/example-2: zoom lens, 14 elements, 18.55 to 28.72 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d15, d18, d20, d25, d33
    1: (18.55, 1.85, 31.21, 34.72, 1.32, 8.22, 0.98, 0.270636),
    2: (21.89, 1.85, 23.36, 29.47, 6.49, 10.63, 6.5, 0.271192),
    3: (28.72, 1.85, 13.36, 21.06, 18.24, 8.66, 15.13, 0.270851),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (4924.37, 1.9938e-05, -4.45209e-08, 9.43125e-11, -1.77451e-13, 0.0),
    8: (0.0, 1.2188e-05, -3.59094e-08, 3.9158e-11, -6.24508e-14, -7.73723e-17),
}  # fmt: skip


def rows(d8, d15, d18, d20, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.047, 2.2, (1.6968, 55.5)),  # 1: stop
        (22.951, 6.56, None),
        (47.989, 1.75, (1.6968, 55.5)),
        (28.366, 7.26, None),
        (-260.952, 1.8, (1.65844, 50.9)),  # 5
        (81.83, 2.32, None),
        (1364.532, 3.6, (1.52996, 55.8)),
        (487.85, d8, None),
        (427.062, 5.95, (1.54814, 45.8)),
        (-42.601, 0.0, None),  # 10
        (0.0, 0.16, None),
        (75.136, 3.37, (1.6727, 32.1)),
        (-424.14, 2.21, None),
        (-55.409, 2.2, (1.65844, 50.9)),
        (-195.296, d15, None),  # 15
        (0.0, 0.44, None),
        (91.299, 2.57, (1.56384, 60.7)),
        (-70.556, d18, None),
        (37.311, 1.0, (1.72342, 38)),
        (23.865, d20, None),  # 20
        (-21.157, 1.35, (1.84666, 23.8)),
        (118.635, 8.16, (1.497, 81.5)),
        (-24.42, 0.15, None),
        (173.326, 7.0, (1.497, 81.5)),
        (-33.892, d25, None),  # 25
        (69.897, 5.5, (1.77071, 23)),
        (-66.419, 1.5, None),
        (-67.804, 1.5, (1.84666, 23.8)),
        (-358.601, 5.93, None),
        (0.0, 30.3, (1.51633, 64.1)),  # 30
        (0.0, 0.0, None),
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
