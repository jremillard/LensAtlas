"""US10216072B2/example-3: zoom lens, 18 elements, 22.71 to 39.97 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 2050.0
STOP = 18

POSITIONS = {  # focal length, F-number, d10, d12, d15, d17, d18, d22, d28, d32
    1: (22.71, 2.4, 48.28, 1.5, 2.99, 38.79, 2.91, 13.02, 0.5, 2.0),
    2: (39.97, 2.4, 3.6, 33.91, 13.04, 2.96, 13.32, 0.5, 25.7, 16.96),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.62775e-06, -3.46421e-09, 5.04723e-12, -6.63877e-15, 8.32186e-18, -6.4123e-21, 2.40865e-24),
    3: (0.0, -3.87324e-06, 1.90376e-10, 7.15252e-13, -1.37458e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d15, d17, d18, d22, d28, d32):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (155.38, 2.45, (1.516, 64.14)),  # 1
        (38.11, 9.36, None),
        (71.96, 2.4, (1.773, 49.6)),
        (42.69, 9.24, None),
        (-331.77, 2.0, (1.497, 81.54)),  # 5
        (89.77, 13.26, None),
        (-46.7, 3.0, (1.497, 81.54)),
        (-298.55, 3.79, None),
        (423.34, 8.33, (1.694, 50.81)),
        (-59.29, d10, None),  # 10
        (78.23, 5.78, (1.678, 55.34)),
        (-462.24, d12, None),
        (48.97, 6.6, (1.717, 29.52)),
        (-89.87, 1.9, (1.805, 25.46)),
        (67.11, d15, None),  # 15
        (161.42, 1.8, (1.717, 47.93)),
        (42.26, d17, None),
        (0.0, d18, None),  # 18: stop
        (-44.03, 1.8, (1.606, 43.71)),
        (-131.54, 1.0, None),  # 20
        (183.3, 4.15, (1.808, 22.76)),
        (-66.3, d22, None),
        (-499.69, 1.8, (1.855, 24.8)),
        (58.38, 5.41, (1.516, 64.14)),
        (-83.92, 0.75, None),  # 25
        (-569.37, 5.84, (1.607, 56.82)),
        (-32.52, 1.93, (1.855, 24.8)),
        (-135.34, d28, None),
        (142.74, 9.56, (1.439, 94.66)),
        (-46.02, 2.0, None),  # 30
        (-45.83, 2.3, (1.673, 38.15)),
        (-63.5, d32, None),
        (81.22, 3.56, (1.946, 18)),
        (203.31, 4.5, None),
        (0.0, 38.7, (1.516, 64)),  # 35
        (0.0, 19.5, (1.841, 25)),
        (0.0, 11.42, None),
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
