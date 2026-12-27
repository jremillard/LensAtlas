"""US8203793B2/example-4: zoom lens, 17 elements, 16.48 to 33.95 mm, f/2.17 to 2.91. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, d9, d16, d22, d30
    1: (16.48, 2.17, 27.32, 0.93, 10.43, 36.24),
    2: (24.02, 2.46, 10.31, 5.03, 6.33, 45.01),
    3: (33.95, 2.91, 0.41, 10.14, 1.22, 56.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1618600.0, 1.80026e-05, -2.76867e-08, 3.3938e-11, -2.65233e-14, 1.00913e-17),
    5: (3.55823, 8.40108e-06, 1.09251e-08, -1.21324e-10, -1.67752e-13, 7.17719e-16),
    30: (-47.3949, 8.04116e-06, 3.07642e-08, -1.16757e-10, -9.2135e-14, 1.62662e-15),
}  # fmt: skip


def rows(d9, d16, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (4738.04, 2.3, (1.788, 47.4)),  # 1
        (20.47, 9.42, None),
        (63.482, 1.8, (1.834, 37.2)),
        (42.877, 0.16, (1.52421, 51.4)),
        (44.912, 6.2, None),  # 5
        (-66.557, 1.6, (1.804, 46.6)),
        (-10056.225, 0.15, None),
        (56.867, 4.5, (1.80518, 25.4)),
        (-1874.518, d9, None),
        (151.952, 1.3, (1.80518, 25.4)),  # 10
        (34.226, 5.2, (1.54072, 47.2)),
        (-465.851, 0.15, None),
        (124.979, 2.55, (1.804, 46.6)),
        (-158.347, 6.67, None),
        (78.911, 3.8, (1.62299, 58.2)),  # 15
        (-59.908, d16, None),
        (0.0, 1.9, None),  # 17: stop
        (-116.563, 1.4, (1.883, 40.8)),
        (-1447.804, 2.36, None),
        (-42.942, 1.1, (1.673, 38.2)),  # 20
        (32.978, 5.5, (1.86, 19.5)),
        (-1666.998, d22, None),
        (24.477, 8.5, (1.54814, 45.8)),
        (-24.695, 1.2, (1.801, 35)),
        (-46.146, 0.2, None),  # 25
        (150.8, 1.2, (1.89676, 23)),
        (15.57, 6.95, (1.54814, 45.8)),
        (147.222, 0.2, None),
        (115.818, 2.9, (1.6398, 34.5)),
        (-124.219, d30, None),  # 30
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
