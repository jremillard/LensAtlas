"""US8094382B2/table-13: zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.7, 15.841, 3.112, 2.883, 0.587068),
    2: (9.62, 3.7, 6.03, 7.966, 2.711, 0.585732),
    3: (19.42, 5.9, 1.0, 18.076, 1.61, 0.583333),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.855e-04, 4.537e-06, -3.887e-07, 4.282e-09),
    4: (0.0, -6.457e-04, 5.67e-05, -2.031e-06, 0.0),
    5: (0.0, -1.039e-03, 2.796e-05, -1.046e-06, 0.0),
    6: (0.0, -3.049e-04, -1.155e-06, 0.0, 0.0),
    10: (0.0, -3.215e-03, -3.05e-04, -7.334e-05, 2.029e-06),
    11: (0.0, 9.505e-04, -9.294e-05, -1.018e-04, 1.002e-05),
    12: (0.0, 5.741e-04, -2.488e-05, 1.098e-06, 0.0),
    13: (0.0, 9.255e-04, -4.512e-05, 1.552e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (68.03, 0.7, (1.6968, 55.5)),  # 1: stop
        (10.108, 1.247, None),
        (22.833, 1.0, (1.54358, 55.7)),
        (5.719, 0.853, None),
        (5.926, 2.1, (1.60641, 27.2)),  # 5
        (13.283, d6, None),
        (4.766, 2.0, (1.883, 40.8)),
        (-7.426, 0.5, (1.76182, 26.6)),
        (4.79, 0.55, None),
        (4.586, 1.1, (1.54358, 55.7)),  # 10
        (4.908, d11, None),
        (19.16, 1.8, (1.54358, 55.7)),
        (-17.349, d13, None),
        (0.0, 0.35, (1.51633, 64.1)),
        (0.0, 0.51, None),  # 15
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d17, None),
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
