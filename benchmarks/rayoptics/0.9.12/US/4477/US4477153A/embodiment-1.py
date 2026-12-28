"""US4477153A/embodiment-1: zoom lens, 11 elements, 20.5 to 34.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d22
    1: (20.5, None, 25.31, 36.4188),
    2: (27, None, 11.19, 43.3142),
    3: (34.5, None, 1.51, 51.2696),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    1: (0.0, 5.52e-06, -3.09e-09, 4.57e-12, -1.16e-15),
}


def rows(d8, d22):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.9, 2.1, (1.72342, 38)),  # 1
        (20.24, 8.89, None),
        (128.58, 3.78, (1.59551, 39.2)),
        (-109.49, 1.94, None),
        (-81.11, 1.94, (1.7725, 49.6)),  # 5
        (33.06, 5.9, None),
        (41.42, 3.55, (1.80518, 25.4)),
        (234.15, d8, None),
        (44.81, 5.85, (1.7725, 49.6)),
        (-398.69, 1.18, None),  # 10
        (0.0, 0.82, None),  # 11: stop
        (56.82, 5.85, (1.8061, 40.9)),
        (-63.65, 2.88, None),
        (-27.4, 3.06, (1.84666, 23.9)),
        (559.54, 3.26, None),  # 15
        (415, 2.36, (1.618, 63.4)),
        (-47.28, 0.66, None),
        (-1900.55, 1.6, (1.834, 37.2)),
        (31.95, 1.51, None),
        (-314.71, 2.81, (1.497, 81.6)),  # 20
        (-26.03, 0.1, None),
        (187.39, 2.85, (1.48749, 70.1)),
        (-47.9, d22, None),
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
