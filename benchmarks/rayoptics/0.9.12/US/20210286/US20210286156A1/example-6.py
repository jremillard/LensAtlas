"""US20210286156A1/example-6: zoom lens, 17 elements, 72.053 to 291.097 mm, f/4.12 to 5.77.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d18, d23, d28
    1: (72.053, 4.12, 2.108, 17.824, 9.041, 12.554, 2.978),
    2: (127.769, 4.9, 35.699, 9.81, 9.39, 12.205, 9.994),
    3: (291.097, 5.77, 72.334, 1.87, 19.307, 2.288, 21.689),
}

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10
    14: (0.0, 0.0, -1.6557317e-06, -8.7163585e-07, 2.3497768e-07, -3.3880102e-08, 2.0590459e-09, 7.502495e-12, -5.2428804e-12),
    15: (0.0, 0.0, 8.5826551e-06, -1.0801504e-06, 2.9070569e-07, -4.305717e-08, 3.2719258e-09, -9.0431876e-11, -2.172509e-12),
}  # fmt: skip


def rows(d5, d12, d18, d23, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (245.94174, 2.0, (1.8061, 33.27)),  # 1
        (100.008, 6.24, (1.48749, 70.42)),
        (-278.46212, 0.15, None),
        (84.82221, 4.54, (1.497, 81.59)),
        (399.21233, d5, None),  # 5
        (179.72328, 2.47, (1.48749, 70.42)),
        (-179.72328, 13.056, None),
        (0.0, 1.01, (1.83481, 42.74)),
        (18.2954, 3.09, (1.89286, 20.36)),
        (38.00289, 2.677, None),  # 10
        (-31.54978, 1.0, (1.91082, 35.25)),
        (-88.17798, d12, None),
        (0.0, 0.75, None),  # 13: stop
        (20.14224, 4.04, (1.58313, 59.38)),
        (100.95599, 7.084, None),  # 15
        (37.52682, 1.0, (1.883, 39.22)),
        (14.2141, 5.14, (1.497, 81.59)),
        (-229.03631, d18, None),
        (142.71745, 2.37, (1.788, 47.37)),
        (-49.04258, 0.846, None),  # 20
        (-23.6923, 1.12, (1.6398, 34.47)),
        (23.6923, 3.76, (1.8707, 40.73)),
        (-46.00978, d23, None),
        (71.77426, 1.0, (1.741, 52.64)),
        (18.58085, 1.552, None),  # 25
        (399.50103, 3.76, (1.64769, 33.79)),
        (-14.6049, 1.01, (1.788, 47.37)),
        (0.0, d28, None),
        (-37.23339, 2.59, (1.91082, 35.25)),
        (-26.66311, 26.284, None),  # 30
        (0.0, 2.85, (1.54763, 54.98)),
        (0.0, 1.123, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
