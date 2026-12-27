"""US12809137B2/example-9: zoom lens, 10 elements, 12.22 to 25.67 mm, f/5.16 to 6.96. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d8, d17, d19
    1: (12.22, 5.16, 20.48, 5.25, 0.77, 25.48),
    2: (17.28, 5.8, 9.46, 4.33, 1.64, 29.15),
    3: (25.67, 6.96, 1.86, 1.87, 2.43, 36.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.460949e-04, -1.2458317e-06, 2.8181619e-09, 0.0),
    4: (0.0, 1.657935e-04, 6.5067691e-07, -2.0117588e-08, -2.7063806e-11),
    5: (0.0, -2.2817861e-04, -7.9652574e-08, -9.4334848e-09, 6.7249834e-11),
    6: (0.0, -2.3758865e-04, -4.909103e-07, 7.1129287e-09, -1.9223715e-11),
    7: (0.0, -4.1132025e-04, -5.4718127e-06, -2.017352e-08, -6.4383003e-09),
    8: (0.0, -2.5549446e-04, -3.6337742e-06, 2.4117375e-09, -3.5250322e-09),
    17: (0.0, 1.4348698e-04, 9.3304013e-07, -2.0844378e-09, 1.9541e-10),
}  # fmt: skip


def rows(d6, d8, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.2932, 1.0002, (1.48749, 70.24)),  # 1
        (12.4999, 4.9263, None),
        (45.8716, 1.6767, (1.54436, 56.03)),
        (10.7063, 5.7315, None),
        (19.3149, 3.2097, (1.66121, 20.35)),  # 5
        (25.4331, d6, None),
        (-20.4673, 2.2304, (1.54436, 56.03)),
        (-10.6539, d8, None),
        (0.0, 4.9167, None),  # 9: stop
        (11.1434, 2.9303, (1.43875, 94.66)),  # 10
        (-10.2336, 0.4761, (1.883, 39.22)),
        (-603.1516, 1.7041, None),
        (-288.4823, 2.0725, (1.60342, 38.03)),
        (-11.0389, 0.0502, None),
        (60.2318, 2.0098, (1.52841, 76.45)),  # 15
        (-16.638, 0.4998, (1.72916, 54.68)),
        (-37.7346, d17, None),
        (-135.5969, 0.4412, (1.77535, 50.31)),
        (15.7746, d19, None),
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
