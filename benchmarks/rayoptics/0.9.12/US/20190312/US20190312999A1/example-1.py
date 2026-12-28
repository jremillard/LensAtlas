"""US20190312999A1/example-1: zoom lens, 14 elements, 12.468 to 57.781 mm, f/2.92 to 4.12. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d23, d25, d27, d29
    1: (12.468, 2.92249, 0.5517, 24.2114, 2.7529, 7.7397, 11.9411, 1.0253),
    2: (26.8405, 3.63149, 13.9307, 7.1726, 3.6118, 7.5145, 22.3695, 1.0362),
    3: (57.7811, 4.1199, 33.6892, 0.2, 2.9434, 13.9936, 31.6155, 0.9462),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    8: (-3.53047, 6.22293e-05, 2.9986e-07, -8.88228e-09, 2.3326e-10, -2.4211e-12, 1.08796e-14),
    9: (0.0, 1.94271e-05, -1.64209e-07, 1.65145e-09, -7.38961e-12, 0.0, 0.0),
    15: (0.0, -2.67495e-05, -4.32483e-07, 2.73657e-09, -1.48711e-10, 1.84758e-12, -8.18122e-15),
    16: (0.0, 1.05076e-06, -4.17305e-07, -1.42321e-09, -2.80039e-11, 3.65868e-13, -3.35745e-16),
    22: (4.53865, -4.16794e-05, -9.8924e-07, 8.02776e-09, -2.75765e-10, 1.40896e-12, 0.0),
    23: (0.0, -6.8201e-06, -1.14308e-06, 1.27628e-08, -2.59262e-10, 1.03955e-12, 0.0),
    24: (0.0, 7.88246e-05, -2.82183e-06, 5.80673e-08, -5.12763e-10, 0.0, 0.0),
    25: (0.0, 7.98435e-05, -2.79673e-06, 5.68685e-08, -5.36803e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d23, d25, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (140.1169, 1.5, (1.71736, 29.5)),  # 1
        (76.0759, 4.195, (1.59349, 67)),
        (870.2592, 0.2, None),
        (50.7004, 4.2988, (1.618, 63.4)),
        (160.5186, d5, None),  # 5
        (135.904, 0.9, (1.8042, 46.5)),
        (10.9399, 4.5386, None),
        (65.3321, 2.0, (1.80569, 40.5)),
        (46.6925, 5.4214, None),
        (-12.8828, 0.75, (1.59282, 68.6)),  # 10
        (-22.4882, 0.2, None),
        (45835.441, 2.0413, (1.92286, 20.9)),
        (-47.0583, d13, None),
        (0.0, 2.3, None),  # 14: stop
        (21.3117, 3.7208, (1.68823, 31.1)),  # 15
        (68.9966, 3.2622, None),
        (22.9564, 4.2, (1.60801, 46.2)),
        (-38.4734, 0.5, None),
        (198.7881, 0.7, (2.001, 29.1)),
        (11.3508, 4.9093, (1.497, 81.6)),  # 20
        (-80.5918, 0.4, None),
        (28.6673, 3.0283, (1.55332, 71.7)),
        (-55.7409, d23, None),
        (90.8791, 1.0, (1.80569, 40.5)),
        (19.3505, d25, None),  # 25
        (28.7855, 1.7458, (1.92286, 20.9)),
        (46.7611, d27, None),
        (0.0, 4.2, (1.5168, 64.2)),
        (0.0, d29, None),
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
