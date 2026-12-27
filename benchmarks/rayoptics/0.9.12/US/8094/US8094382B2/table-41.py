"""US8094382B2/table-41: zoom lens, 7 elements, 5 to 19.42 mm, f/2.7 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d17
    1: (5.0, 2.7, 15.63, 3.741, 2.688, 0.590404),
    2: (9.62, 3.7, 6.209, 8.911, 2.364, 0.590445),
    3: (19.42, 5.9, 1.0, 18.857, 1.796, 0.591401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.963e-04, -2.554e-05, 3.308e-07, -3.143e-09),
    4: (0.0, 3.428e-04, 2.967e-05, -1.584e-06, 0.0),
    5: (0.0, -8.426e-04, 4.634e-05, -1.317e-06, 2.016e-09),
    6: (0.0, -6.056e-04, 2.143e-05, -6.433e-07, 0.0),
    10: (0.0, -2.354e-03, -2.696e-04, -4.764e-05, -2.013e-06),
    11: (0.0, 2.21e-03, 7.862e-05, -1.067e-04, 8.766e-06),
    12: (0.0, 5.234e-04, -2.642e-05, 1.165e-06, 0.0),
    13: (0.0, 1.135e-03, -4.95e-05, 1.635e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-170.949, 0.7, (1.64, 60.2)),  # 1: stop
        (10.784, 0.444, None),
        (13.915, 0.9, (1.54358, 55.7)),
        (6.051, 1.306, None),
        (7.057, 2.2, (1.60641, 27.2)),  # 5
        (13.48, d6, None),
        (4.797, 2.0, (1.883, 40.8)),
        (-7.325, 0.5, (1.74077, 27.8)),
        (4.297, 0.164, None),
        (4.149, 1.1, (1.54358, 55.7)),  # 10
        (4.788, d11, None),
        (23.259, 1.8, (1.54358, 55.7)),
        (-11.921, d13, None),
        (0.0, 0.35, (1.51633, 64.1)),
        (0.0, 0.51, None),  # 15
        (0.0, 0.5, (1.51633, 55.7)),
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
