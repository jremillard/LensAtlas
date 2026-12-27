"""US7248416B2/table-7: zoom lens, 17 elements, 12.3 to 34.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d14, d20, d28; F/4 is assumed, no result depends on it
    1: (12.3, 4.0, 34.72, 2.75, 6.09, 37.889503),
    2: (20.0, 4.0, 15.57, 5.97, 5.2, 46.915602),
    3: (34.5, 4.0, 3.94, 11.25, 2.2, 63.598854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.6314e-05, -2.3372e-08, 2.8111e-11, -1.2557e-14),
    6: (0.0, 1.5008e-05, -3.956e-08, -4.4122e-11, 4.2243e-13),
    26: (0.0, -1.2831e-05, -1.8041e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (117.127, 2.1, (1.7725, 49.6)),  # 1: stop
        (29.886, 4.14, None),
        (50.059, 1.7, (1.73126, 53)),
        (21.41, 12.11, None),
        (-135.838, 1.95, (1.74534, 53)),  # 5
        (27.089, 2.49, None),
        (29.994, 3.64, (1.82555, 24.6)),
        (120.872, d8, None),
        (29.694, 1.0, (1.80518, 25.4)),
        (16.604, 3.96, (1.52367, 49.8)),  # 10
        (-141.762, 0.1, None),
        (27.47, 4.9, (1.497, 81.6)),
        (-18.337, 1.0, (1.8004, 42.2)),
        (-29.306, d14, None),
        (-44.364, 2.53, (1.84666, 23.8)),  # 15
        (-13.71, 1.0, (1.81674, 38)),
        (438.367, 0.93, None),
        (-34.805, 1.0, (1.804, 46.6)),
        (23.818, 2.2, (1.80518, 25.4)),
        (-194.537, d20, None),  # 20
        (97.963, 4.33, (1.497, 81.6)),
        (-17.216, 0.1, None),
        (-53.058, 5.03, (1.48749, 70.2)),
        (-12.949, 1.0, (1.80518, 25.4)),
        (-41.506, 0.1, None),  # 25
        (-292.968, 0.1, (1.52972, 42.7)),
        (-39.18, 1.12, (1.48749, 70.2)),
        (-46.99, d28, None),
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
