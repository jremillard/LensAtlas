"""US20200142168A1/example-1: zoom lens, 21 elements, 24.8 to 67.85 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, d7, d18, d20, d30, d39
    1: (24.8, 2.92, 48.945, 1.802, 2.088, 17.692, 41.035),
    2: (50.01, 2.92, 10.93, 17.931, 4.668, 7.68, 48.522),
    3: (67.85, 2.92, 1.902, 29.439, 3.62, 1.492, 55.686),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    2: (-1.0, 2.2151e-06, 2.5769e-09, -6.015e-12, 1.092e-14, -7.29e-18),
    3: (0.0, -3.8343e-07, 7.9334e-10, -3.5363e-12, 5.0812e-15, -3.4337e-18),
    31: (0.0, 4.8089e-06, 5.0698e-10, -2.7314e-12, -7.7815e-16, 0.0),
    39: (0.0, 7.5654e-06, -9.886e-10, 5.6174e-12, -8.0775e-15, 0.0),
}


def rows(d7, d18, d20, d30, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (121.85638, 2.9, (1.74389, 49.5)),  # 1
        (29.6367, 15.36, None),
        (-197.50816, 0.2, (1.56093, 36.6)),
        (-169.39125, 2.1, (1.804, 46.6)),
        (60.51496, 0.15, None),  # 5
        (52.85097, 5.6, (2.001, 29.1)),
        (146.47986, d7, None),
        (148.41161, 3.0, (1.59349, 67)),
        (-517.10678, 0.1, None),
        (49.87002, 3.5, (1.59349, 67)),  # 10
        (157.3519, 4.762, None),
        (87.49334, 4.8, (1.59349, 67)),
        (-132.224, 1.5, (1.90366, 31.3)),
        (45.76622, 1.64, None),
        (78.93526, 4.45, (1.7725, 49.6)),  # 15
        (-176.75459, 7.735, None),
        (57.14809, 5.3, (1.816, 46.6)),
        (-583.40702, d18, None),
        (0.0, 1.2, None),
        (0.0, d20, None),  # 20: stop
        (-141.85186, 1.2, (1.804, 46.6)),
        (33.20059, 4.36, None),
        (-33.72704, 1.2, (1.603, 65.4)),
        (-60.0953, 0.1, None),
        (65.48868, 3.15, (1.84666, 23.8)),  # 25
        (-127.25009, 1.25, None),
        (-119.24441, 1.1, (1.59349, 67)),
        (67.70394, 1.15, None),
        (62.368, 2.1, (1.80518, 25.5)),
        (107.42, d30, None),  # 30
        (119.87584, 4.7, (1.55332, 71.7)),
        (-115.00129, 0.1, None),
        (71.95116, 1.4, (1.83481, 42.7)),
        (38.488, 6.8, (1.59319, 67.9)),
        (-237.01429, 0.28, None),  # 35
        (43.00799, 9.5, (1.49782, 82.6)),
        (-42.999, 1.4, (1.80518, 25.5)),
        (98.941, 4.6, (1.6935, 53.3)),
        (462.40647, d39, None),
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
