"""US5710669A/example-11: zoom lens, 15 elements, 17.5 to 34.1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d11, d18, d27
    1: (17.5, 2.9, 19.15, 0.8, 7.83, 40.048),
    2: (27.54, 2.9, 5.23, 5.96, 2.66, 50.7633),
    3: (34.1, 2.9, 1.12, 8.75, -0.13, 58.056),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    1: (0.0, 8.373e-06, -4.109e-09, 7.289e-12, -4.049e-15, 5.018e-18, 0.0),
    27: (0.0, 9.765e-06, 1.654e-08, -1.272e-10, 1.632e-12, -7.311e-15, 1.347e-17),
}


def rows(d6, d11, d18, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (67.25, 2.0, (1.7725, 49.6)),  # 1
        (19.12, 15.74, None),
        (-55.16, 1.2, (1.83481, 42.7)),
        (114.52, 1.7, None),
        (168.53, 3.0, (1.80518, 25.4)),  # 5
        (-113.04, d6, None),
        (111.84, 1.0, (1.85026, 32.3)),
        (26.55, 4.5, (1.48749, 70.2)),
        (-85.81, 0.15, None),
        (36.27, 4.35, (1.744, 44.8)),  # 10
        (-73.04, d11, None),
        (0.0, 2.41, None),  # 12: stop
        (-80.87, 1.2, (1.883, 40.8)),
        (172.47, 2.13, None),
        (-35, 2.1, (1.6968, 55.5)),  # 15
        (29.9, 4.2, (1.84666, 23.9)),
        (-142.6, 1.5, None),
        (0.0, d18, None),
        (28.75, 4.76, (1.497, 81.6)),
        (127.85, 5.62, (1.713, 53.8)),  # 20
        (-29.07, 1.2, (1.84666, 23.8)),
        (-86.56, 0.2, None),
        (42.85, 1.3, (1.84666, 23.8)),
        (24.58, 1.32, None),
        (34.67, 7.45, (1.48749, 70.2)),  # 25
        (-32.09, 1.6, (1.834, 37.2)),
        (-51.54, d27, None),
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
