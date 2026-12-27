"""US9507169B2/example-8: zoom lens, 14 elements, 72.1 to 203.54 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d10, d18, d21
    1: (72.1, 4.12, 1.5, 17.909, 10.049, 15.516),
    2: (119.96, 4.12, 59.243, 18.098, 2.856, 22.71),
    3: (203.54, 4.12, 82.909, 1.5, 2.508, 23.058),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -1.7661e-05, -1.762e-08, 2.8553e-11, -5.7066e-13),
    18: (0.0, 8.9046e-06, -2.6251e-08, 8.8222e-11, -7.6672e-13),
}  # fmt: skip


def rows(d5, d10, d18, d21):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (122.657, 4.131, (1.618, 63.4)),  # 1
        (-2798.9, 0.2, None),
        (134.158, 1.5, (1.7015, 41.15)),
        (54.357, 6.456, (1.497, 81.61)),
        (666.872, d5, None),  # 5
        (540.538, 1.0, (1.8061, 40.73)),
        (18.742, 3.863, (1.8467, 23.78)),
        (61.764, 1.82, None),
        (-70.462, 1.0, (1.9108, 35.25)),
        (236.022, d10, None),  # 10
        (30.99, 3.429, (1.9108, 35.25)),
        (193.165, 2.826, None),
        (0.0, 1.0, None),  # 13: stop
        (34.046, 4.825, (1.497, 81.61)),
        (-41.99, 1.0, (1.9037, 31.31)),  # 15
        (28.783, 3.844, None),
        (24.849, 5.685, (1.4971, 81.56)),
        (-31.596, d18, None),
        (148.678, 1.153, (1.6889, 31.16)),
        (208.098, 0.7, (1.4875, 70.44)),  # 20
        (26.774, d21, None),
        (-60.779, 2.637, (1.7847, 25.72)),
        (-29.036, 8.194, None),
        (-21.554, 1.0, (1.4875, 70.44)),
        (-220.94, 25.76, None),  # 25
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
