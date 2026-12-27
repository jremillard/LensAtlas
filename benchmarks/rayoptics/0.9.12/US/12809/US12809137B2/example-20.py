"""US12809137B2/example-20: zoom lens, 10 elements, 13.23 to 29.1 mm, f/5.1 to 7.51. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d14, d16, d18, d20
    1: (13.23, 5.1, 27.02, 0.05, 4.97, 7.45, 10.36),
    2: (19.62, 6.29, 16.79, 0.09, 3.82, 12.08, 15.36),
    3: (29.1, 7.51, 6.8, 0.25, 1.78, 2.08, 34.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -8.2147757e-06, 6.8056375e-07, -1.311076e-09, -1.018562e-11, 0.0),
    6: (0.0, -1.2315091e-05, 6.8281505e-07, -2.5455416e-09, -6.1687528e-12, 0.0),
    13: (0.0, -3.452626e-04, -1.1789116e-05, 5.1003799e-08, -1.960588e-08, 0.0),
    14: (0.0, 3.2304968e-04, -1.5594896e-05, 1.1877028e-07, -8.3499544e-09, 0.0),
    17: (0.0, 2.2672203e-04, 4.4082312e-06, -5.6236586e-07, 1.0692935e-08, -1.39564e-14),
    18: (0.0, -4.8793273e-06, 5.6498262e-06, -4.1816205e-07, 6.6632442e-09, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.0985, 0.9998, (1.77535, 50.31)),  # 1
        (14.2821, 6.6926, None),
        (117.5809, 0.75, (1.6516, 58.54)),
        (18.7159, 3.0, None),
        (406.9518, 2.3872, (1.66121, 20.35)),  # 5
        (-64.5994, d6, None),
        (46.8649, 2.3694, (1.77535, 50.31)),
        (-63.0004, 0.9947, None),
        (0.0, 3.3182, None),  # 9: stop
        (21.1088, 2.5098, (1.497, 81.54)),  # 10
        (-11.1502, 0.7, (1.95375, 32.32)),
        (-27.9015, 0.7557, None),
        (34.3608, 3.4384, (1.54436, 56.03)),
        (-8.349, d14, None),
        (-92.4971, 0.875, (1.64, 60.08)),  # 15
        (9.7688, d16, None),
        (214.9332, 0.9998, (1.54436, 56.03)),
        (15.3397, d18, None),
        (36.6521, 2.5458, (1.48749, 70.24)),
        (0.0, d20, None),  # 20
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
