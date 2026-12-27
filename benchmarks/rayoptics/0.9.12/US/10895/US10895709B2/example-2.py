"""US10895709B2/example-2: zoom lens, 9 elements, 7.64 to 8.49 mm, f/2.77 to 2.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d10, d16, d18
    1: (7.64, 2.77, 7.03, 45.19, 0.16, 19.48),
    2: (8.49, 2.88, 24.1, 11.66, 6.25, 15.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (100.496, -4.72863e-06, -9.63841e-09, 2.20544e-11, -5.91022e-14, 0.0),
    10: (0.946797, 4.57154e-06, 5.29316e-09, -4.67089e-12, 6.43843e-14, -5.45576e-17),
    12: (0.0, -1.19114e-05, -1.4366e-09, -2.68917e-10, 0.0, 0.0),
    18: (0.0, 3.65423e-06, -3.001e-08, -6.18983e-10, 1.45808e-12, 0.0),
}  # fmt: skip


def rows(d8, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (132.714, 2.0, (1.48749, 70.2)),  # 1
        (33.585, 10.54, None),
        (53.406, 1.5, (1.67529, 59.3)),
        (24.11, 19.01, None),
        (-50.122, 1.5, (1.43875, 94.7)),  # 5
        (22.866, 6.75, None),
        (65.611, 3.79, (1.77104, 49.6)),
        (191.883, d8, None),
        (-44.898, 7.41, (1.43875, 94.7)),
        (-29.515, d10, None),  # 10
        (0.0, 0.5, None),  # 11: stop
        (19.205, 2.4, (1.6223, 64.7)),
        (178.006, 13.08, None),
        (27.239, 1.6, (1.89246, 28.4)),
        (11.257, 5.07, (1.43875, 94.7)),  # 15
        (-586.919, d16, None),
        (28.11, 3.0, (1.55332, 71.7)),
        (118.344, d18, None),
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
