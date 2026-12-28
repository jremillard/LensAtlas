"""US9720212B2/example-1: zoom lens, 10 elements, 10.3 to 17.46 mm, f/3.6 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d7, d11, d13, d19
    1: (10.3, 3.6, 18.9, 2.2, 5.28, 18.711444),
    2: (14.446, 3.8, 6.736, 2.653, 4.827, 23.388432),
    3: (17.46, 4.0, 1.5, 2.531, 4.949, 27.066919),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.314, 4.31224e-05, -1.3222e-07, 2.99819e-10, -2.7839e-13),
    5: (0.0, 7.10349e-05, -8.42565e-07, 4.41042e-09, -1.13098e-11),
    13: (0.0, 6.38833e-05, -2.64152e-06, 1.53106e-07, -3.47671e-09),
    15: (0.0, 1.96739e-04, 3.07661e-07, 6.00068e-10, 1.86436e-11),
}  # fmt: skip


def rows(d7, d11, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.6111, 1.8, (1.883, 40.8)),  # 1
        (15.6992, 7.61, None),
        (-295.8593, 1.2, (1.8042, 46.5)),
        (18.3669, 0.15, (1.52421, 51.4)),
        (19.0, 5.19, None),  # 5
        (29.7423, 6.0, (1.7552, 27.5)),
        (-371.9387, d7, None),
        (14.1157, 0.75, (1.91082, 35.3)),
        (8.0114, 4.0, (1.65844, 50.9)),
        (-60.6241, 1.0, None),  # 10
        (0.0, d11, None),  # 11: stop
        (-102.4114, 1.0, (1.497, 81.6)),
        (36.0581, d13, None),
        (20.1023, 4.49, (1.618, 63.3)),
        (-10.3835, 0.52, None),  # 15
        (-14.9245, 0.8, (1.91082, 35.3)),
        (21.3111, 0.71, None),
        (60.2211, 3.28, (1.497, 81.6)),
        (-17.4924, d19, None),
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
