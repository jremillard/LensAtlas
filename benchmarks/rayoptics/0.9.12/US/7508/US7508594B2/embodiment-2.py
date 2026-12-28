"""US7508594B2/embodiment-2: zoom lens, 19 elements, 12.3 to 34.5 mm, f/3.6 to 5.9. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d10, d15, d22, d31
    1: (12.3, 3.6, 26.39, 2.8, 14.17, 37.901071),
    2: (18.01, 4.0, 13.76, 6.63, 10.34, 43.58194),
    3: (34.5, 5.9, 2.5, 14.78, 2.2, 61.253397),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -3.5544e-05, -2.7224e-08, -1.9752e-11),
    7: (0.0, 6.4089e-06, 3.4632e-08, 1.7295e-10),
    29: (0.0, -2.4048e-05, -2.3473e-08, 1.7971e-11),
}  # fmt: skip


def rows(d10, d15, d22, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (598.572, 2.88, (1.53172, 48.9)),  # 1
        (-598.572, 0.2, None),
        (80.29, 2.0, (1.804, 46.6)),
        (18.158, 5.78, None),
        (30.961, 2.2, (1.52538, 56.3)),  # 5
        (17.5, 11.18, None),
        (208.181, 0.2, (1.52972, 42.7)),
        (102.44, 1.5, (1.804, 46.6)),
        (24.291, 5.6, (1.71736, 29.5)),
        (90.685, d10, None),  # 10
        (60.821, 1.2, (1.84666, 23.8)),
        (17.218, 3.52, (1.54072, 47.2)),
        (-59.294, 1.25, None),
        (24.832, 3.01, (1.59551, 39.2)),
        (-49.682, d15, None),  # 15
        (0.0, 0.23, None),  # 16: stop
        (-81.614, 2.02, (1.80518, 25.4)),
        (-19.812, 1.1, (1.804, 46.6)),
        (86.641, 0.8, None),
        (-37.35, 1.1, (1.7859, 44.2)),  # 20
        (13.396, 3.09, (1.8061, 33.3)),
        (-237.163, d22, None),
        (35.712, 5.63, (1.497, 81.6)),
        (-16.243, 1.2, (1.834, 37.2)),
        (-21.456, 0.1, None),  # 25
        (227.248, 4.86, (1.497, 81.6)),
        (-19.929, 1.0, (1.8061, 33.3)),
        (103.85, 0.98, None),
        (-620.276, 0.1, (1.52972, 42.7)),
        (-620.276, 3.56, (1.48749, 70.2)),  # 30
        (-26.123, d31, None),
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
