"""US6870688B2/example-1: zoom lens, 9 elements, 7.4 to 21.3 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d15, d21
    1: (7.4, 2.8, 25.0716, 6.7504, 1.0272),
    2: (12.5, 3.5, 11.2706, 12.5982, 1.0273),
    3: (21.3, 4.7, 3, 22.6956, 1.0196),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-0.9, 0.00012731, 1.3432e-06, -7.3559e-09, 1.3054e-10),
    8: (0.0, -0.00011327, -1.12e-06, 1.6579e-08, -7.0021e-10),
    16: (0.0, -2.5282e-05, 1.9286e-06, -4.8517e-08, 5.5036e-10),
}


def rows(d6, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.0783, 1.5, (1.74014, 49.18)),  # 1
        (7.6961, 5.8, None),
        (-155.8785, 0.9, (1.58913, 61.18)),
        (31.7824, 0.55, None),
        (16.8801, 2.2, (1.80518, 25.43)),  # 5
        (44.0584, d6, None),
        (0.0, 1.9, None),  # 7: stop
        (8.8511, 2.45, (1.6935, 53.22)),
        (-166.6376, 0.1, None),
        (13.4713, 2.3, (1.713, 53.85)),  # 10
        (-13.4713, 0.9, (1.8044, 39.59)),
        (6.8062, 0.8, None),
        (22.1392, 0.9, (1.834, 37.17)),
        (6.5885, 2.45, (1.60311, 60.68)),
        (-34.6543, d15, None),  # 15
        (17.0899, 2.4, (1.58313, 59.62)),
        (46.4912, 1.8, None),
        (0.0, 2.76, (1.4585, 68)),
        (0.0, 1.441, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
