"""US10031322B2/example-7: zoom lens, 10 elements, 5.8 to 14.5 mm, f/2.69 to 4.54. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d9, d19, d21
    1: (5.8, 2.688, 14.10553, 1.54225, 2.3279),
    2: (9.17005, 3.4974, 7.78994, 5.16705, 5.01801),
    3: (14.49992, 4.5402, 2.48873, 2.56297, 12.92472),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -9.3483e-05, 1.4787e-07, -4.562e-08),
    11: (0.0, -2.6863e-04, -1.0879e-07, 3.8711e-09),
    22: (0.0, -4.8081e-04, 5.9535e-06, -1.6767e-07),
}  # fmt: skip


def rows(d9, d19, d21):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.076, 1.4, (1.7432, 49.34)),  # 1
        (7.9352, 2.8, None),
        (0.0, 6.5, (1.56883, 56.36)),
        (0.0, 6.0, (1.56883, 56.36)),
        (0.0, 0.8, None),  # 5
        (-18.861, 0.8, (1.72916, 54.68)),
        (29.746, 0.5273, None),
        (25.185, 1.9, (1.84666, 23.78)),
        (-121.8149, d9, None),
        (0.0, 0.8, None),  # 10: stop
        (11.8772, 1.9992, (1.497, 81.54)),
        (-22.2117, 0.3, None),
        (8.0295, 1.9997, (1.48749, 70.23)),
        (-16.2855, 0.7997, (1.64769, 33.79)),
        (-52.6732, 0.3, None),  # 15
        (7.3242, 1.3308, (1.84666, 23.78)),
        (4.4772, 1.2, None),
        (17.2769, 1.1317, (1.8061, 40.92)),
        (6.2199, d19, None),
        (9.0812, 2.0, (1.618, 63.33)),  # 20
        (19.8406, d21, None),
        (-34.2139, 2.0, (1.58313, 59.38)),
        (-9.7728, 1.0032, None),
        (0.0, 1.44, (1.54771, 62.84)),
        (0.0, 0.8, None),  # 25
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 1.0003, None),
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
print(json.dumps(out))
