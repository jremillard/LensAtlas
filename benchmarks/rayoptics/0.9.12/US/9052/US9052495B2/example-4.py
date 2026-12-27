"""US9052495B2/example-4: zoom lens, 15 elements, 10.3 to 21.34 mm, f/3.5 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d8, d14, d18, d29
    1: (10.3, 3.5, 21.14, 1.0, 8.92, 35.0),
    2: (15.0, 4.6, 9.36, 4.7, 5.54, 41.57),
    3: (21.34, 4.6, 2.0, 8.26, 1.64, 51.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.94704e-05, -5.82827e-08, 8.40205e-11, -6.6591e-14, 2.46886e-17),
    3: (0.0, 5.60878e-05, -7.60144e-08, -4.65255e-11, -6.09475e-13, -1.77724e-15),
    4: (0.0, 6.28598e-05, 1.26549e-07, -1.4628e-09, -1.42785e-12, 5.23282e-15),
    22: (0.0, 1.05153e-05, 2.20969e-07, -5.59498e-10, -4.5298e-11, -2.54116e-13),
    23: (0.0, 6.18289e-06, 9.01131e-09, 1.64368e-09, 2.05006e-11, -1.01968e-12),
    29: (0.0, 2.90768e-05, -5.88992e-08, 2.76267e-09, -2.84468e-11, 1.22038e-13),
}  # fmt: skip


def rows(d8, d14, d18, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-372.367, 3.5, (1.58313, 59.4)),  # 1
        (16.35, 3.58, None),
        (21.886, 2.0, (1.6404, 18.9)),
        (19.097, 11.45, None),
        (-72.041, 1.31, (1.65844, 50.9)),  # 5
        (21.824, 0.32, None),
        (22.608, 4.56, (1.84666, 23.8)),
        (65.598, d8, None),
        (93.4, 1.41, (1.91082, 35.3)),
        (10.96, 3.39, (1.61293, 37)),  # 10
        (-112.95, 2.0, None),
        (0.0, 1.21, None),  # 12: stop
        (23.513, 3.02, (1.51742, 52.4)),
        (-22.43, d14, None),
        (-55.811, 0.8, (1.883, 40.8)),  # 15
        (32.04, 0.15, None),
        (24.611, 2.25, (1.84666, 23.8)),
        (92.214, d18, None),
        (31.37, 4.32, (1.48749, 70.2)),
        (-17.201, 1.0, (1.80518, 25.4)),  # 20
        (25.438, 0.2, None),
        (28.353, 2.39, (1.6404, 18.9)),
        (-226.849, 0.29, None),
        (-142.155, 3.99, (1.48749, 70.2)),
        (-17.985, 0.15, None),  # 25
        (60.79, 1.0, (1.5311, 55.9)),
        (16.576, 0.05, None),
        (16.576, 6.14, (1.48749, 70.2)),
        (-143.986, d29, None),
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
