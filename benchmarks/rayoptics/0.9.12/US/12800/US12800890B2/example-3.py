"""US12800890B2/example-3: zoom lens, 10 elements, 14.4 to 29.1 mm, f/4.1 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d15, d17
    1: (14.4, 4.1, 15.91, 1.52, 1.79),
    2: (20.11, 5.05, 8.35, 1.0, 9.88),
    3: (29.1, 6.4, 0.78, 5.75, 12.7),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.30355e-04, 8.21595e-07, -4.36076e-09),
    4: (0.0, -2.09893e-04, 7.93554e-07, -6.47934e-09),
    16: (0.0, 2.01749e-04, 1.42226e-06, -3.81941e-08),
    17: (0.0, 2.13559e-04, 9.56327e-07, -2.86682e-08),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (121.561, 1.0, (1.7725, 49.6)),  # 1
        (11.453, 4.23, None),
        (32.011, 2.5, (1.5311, 55.9)),
        (17.762, 2.6, None),
        (35.611, 3.92, (1.84666, 23.8)),  # 5
        (295.075, d6, None),
        (21.604, 5.36, (1.7725, 49.6)),
        (-124.853, 2.01, None),
        (0.0, 1.38, None),  # 9: stop
        (12.132, 1.83, (1.60311, 60.6)),  # 10
        (44.069, 0.37, None),
        (-41.117, 1.0, (1.69895, 30.1)),
        (11.231, 0.53, None),
        (23.494, 3.51, (1.59282, 68.6)),
        (-19.891, d15, None),  # 15
        (-28.509, 2.0, (1.58313, 59.4)),
        (-97.03, d17, None),
        (-2406.291, 1.0, (1.618, 63.4)),
        (51.44, 5.98, None),
        (56.259, 6.1, (1.63854, 55.4)),  # 20
        (-42.231, 13.95, None),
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
