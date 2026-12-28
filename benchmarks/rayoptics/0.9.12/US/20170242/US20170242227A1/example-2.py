"""US20170242227A1/example-2: zoom lens, 11 elements, 12.464 to 57.784 mm, f/3.62 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d19, d21
    1: (12.4644, 3.62207, 0.7565, 26.1, 1.8729, 5.7284, 14.23627),
    2: (26.8412, 4.74375, 7.6661, 7.693, 5.217, 13.1812, 14.23646),
    3: (57.7842, 5.84637, 35.5513, 2.709, 5.6168, 23.4348, 14.23623),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    11: (0.0, -3.5522e-05, -1.08362e-06, 5.77171e-08, -1.67254e-09, 1.9013e-11),
    13: (0.0, -5.32137e-06, -5.6696e-07, 5.95887e-08, 2.2884e-10, -3.91081e-11),
    14: (0.0, 3.67775e-05, -3.06523e-06, 2.38448e-07, -5.97129e-09, 3.84009e-11),
    18: (0.0, -0.000215771, 5.28419e-06, -5.21315e-08, 5.99872e-10, -2.83037e-11),
    19: (0.0, -0.000246865, 3.87923e-06, 2.22954e-08, -3.01584e-09, 3.30166e-11),
}  # fmt: skip


def rows(d3, d9, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.9439, 1.2, (1.8061, 33.3)),  # 1
        (26.918, 8.0, (1.5168, 64.2)),
        (268.0757, d3, None),
        (74.561, 1.1, (1.90366, 31.3)),
        (11.9, 5.7413, None),  # 5
        (-55.593, 0.8, (1.62041, 60.3)),
        (27.728, 1.7927, None),
        (22.824, 2.1, (1.94595, 18)),
        (66.833, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (24.859, 2.5, (1.58699, 59.5)),
        (-37.135, 5.8893, None),
        (26.541, 1.66, (1.5338, 55.6)),
        (-95.2529, 1.0, None),
        (117.8516, 0.6, (1.738, 32.3)),  # 15
        (9.791, 3.25, (1.497, 81.6)),
        (-18.0607, d17, None),
        (-215.46, 1.2143, (1.5338, 55.6)),
        (11.623, d19, None),
        (-1000, 4.0445, (1.51742, 52.1)),  # 20
        (-25.0079, d21, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
