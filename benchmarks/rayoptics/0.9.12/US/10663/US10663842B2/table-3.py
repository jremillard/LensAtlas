"""US10663842B2/table-3: zoom lens, 18 elements, 22.75 to 39.94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, d10, d12, d15, d17, d22, d28, d32; F/4 is assumed, no result depends on it
    1: (22.75, 4.0, 30.14, 2.5, 4.01, 41.36, 5.56, 6.3, 8.26),
    2: (39.94, 4.0, 6.92, 18.42, 15.31, 5.92, 2.0, 18.28, 31.28),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 0.0, 5.16896e-06, -4.15299e-09, 5.37865e-12, -6.25089e-15, 5.43666e-18, -2.78033e-21),
    3: (0.0, 0.0, -3.32174e-06, 6.96215e-10, -7.14958e-13, -1.72774e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d15, d17, d22, d28, d32):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (468.6, 3.0, (1.516, 64.14)),  # 1
        (46.55, 11.52, None),
        (49.28, 3.0, (1.773, 49.6)),
        (37.26, 14.71, None),
        (-368.58, 2.1, (1.497, 81.54)),  # 5
        (70.94, 8.98, None),
        (-43.56, 2.0, (1.497, 81.54)),
        (768.82, 2.0, None),
        (284.0, 6.37, (1.694, 50.81)),
        (-68.34, d10, None),  # 10
        (89.65, 5.22, (1.678, 55.34)),
        (-150.3, d12, None),
        (64.33, 5.88, (1.717, 29.52)),
        (-118.57, 1.84, (1.805, 25.46)),
        (236.69, d15, None),  # 15
        (-534.01, 1.6, (1.717, 47.93)),
        (50.74, d17, None),  # 17: stop
        (0.0, 7.19, None),
        (-34.96, 1.6, (1.606, 43.71)),
        (-208.44, 0.75, None),  # 20
        (107.46, 5.49, (1.808, 22.76)),
        (-64.68, d22, None),
        (-235.06, 1.8, (1.855, 24.8)),
        (58.66, 7.54, (1.516, 64.14)),
        (-58.66, 1.0, None),  # 25
        (-424.2, 8.42, (1.607, 56.82)),
        (-29.25, 1.9, (1.855, 24.8)),
        (-86.96, d28, None),
        (145.43, 9.12, (1.439, 94.66)),
        (-43.56, 2.0, None),  # 30
        (-42.7, 2.25, (1.673, 38.15)),
        (-79.0, d32, None),
        (83.91, 4.58, (1.946, 18)),
        (274.51, 4.5, None),
        (0.0, 38.7, (1.516, 64)),  # 35
        (0.0, 19.5, (1.841, 25)),
        (0.0, 9.77, None),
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
    # From surface 34, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[33:-1])
    )
print(json.dumps(out))
