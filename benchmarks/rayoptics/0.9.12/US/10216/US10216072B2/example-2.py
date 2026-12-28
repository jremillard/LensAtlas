"""US10216072B2/example-2: zoom lens, 18 elements, 22.75 to 39.95 mm, f/2.1 to 2.4. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 2050.0
STOP = 18

POSITIONS = {  # focal length, F-number, d10, d12, d15, d17, d22, d28, d32
    1: (22.75, 2.1, 29.57, 2.74, 3.82, 42.51, 5.46, 7.0, 8.25),
    2: (39.95, 2.4, 6.71, 19.29, 15.2, 5.9, 2.0, 18.81, 31.44),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.50043e-06, -4.30592e-09, 5.6026e-12, -6.3866e-15, 5.58265e-18, -2.90423e-21, 6.72507e-25),
    3: (0.0, -3.76733e-06, 1.00492e-09, -5.47304e-13, -2.42846e-16, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d15, d17, d22, d28, d32):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (270.0, 3.0, (1.516, 64.1)),  # 1
        (55.1, 9.15, None),
        (47.76, 3.0, (1.773, 49.6)),
        (32.52, 15.12, None),
        (-165.03, 2.1, (1.497, 81.5)),  # 5
        (85.07, 9.92, None),
        (-43.38, 2.0, (1.497, 81.5)),
        (410.26, 2.0, None),
        (295.69, 6.57, (1.694, 50.8)),
        (-65.07, d10, None),  # 10
        (90.37, 5.27, (1.678, 55.3)),
        (-149.07, d12, None),
        (65.54, 5.78, (1.717, 29.5)),
        (-105.92, 1.82, (1.805, 25.5)),
        (265.23, d15, None),  # 15
        (-535.15, 1.6, (1.717, 47.9)),
        (51.25, d17, None),
        (0.0, 7.21, None),  # 18: stop
        (-34.79, 1.6, (1.606, 43.7)),
        (-207.38, 0.75, None),  # 20
        (109.65, 5.47, (1.808, 22.8)),
        (-64.52, d22, None),
        (-318.9, 1.8, (1.855, 24.8)),
        (57.21, 7.66, (1.516, 64.1)),
        (-57.21, 1.02, None),  # 25
        (-230.21, 8.2, (1.607, 56.8)),
        (-28.77, 2.0, (1.855, 24.8)),
        (-83.44, d28, None),
        (131.5, 9.66, (1.439, 94.7)),
        (-44.09, 2.0, None),  # 30
        (-43.36, 2.1, (1.673, 38.2)),
        (-81.27, d32, None),
        (77.43, 3.82, (1.946, 18)),
        (210.39, 4.5, None),
        (0.0, 38.7, (1.516, 64)),  # 35
        (0.0, 19.5, (1.841, 25)),
        (0.0, 9.86, None),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 34, the last one with power.
    out[f"bf_{position}"] = first_order(build(table, focal / f_number)).bfl + (
        sum(thickness for _, thickness, _ in table[33:-1])
    )
print(json.dumps(out))
