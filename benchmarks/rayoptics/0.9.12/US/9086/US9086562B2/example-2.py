"""US9086562B2/example-2: zoom lens, 13 elements, 28.83 to 72.81 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d3, d12, d22, d24, d26
    1: (28.83, 4.12, 1.0, 15.594, 6.87, 7.931, 26.207),
    2: (45.51, 4.12, 14.87, 7.003, 6.653, 8.148, 33.491),
    3: (72.81, 4.12, 26.404, 1.5, 2.0, 12.801, 47.521),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 8.4058e-06, -2.4288e-08, 3.5721e-11, -8.8178e-14),
    11: (0.0, 5.3765e-06, 4.8312e-08, -2.9351e-10, 1.7906e-12),
    13: (0.0, -1.4169e-05, -9.841e-08, 1.9167e-09, -8.5597e-12),
    14: (0.0, -1.1007e-05, -7.1114e-08, 1.5522e-09, -6.862e-12),
    21: (0.0, -2.6511e-05, 6.349e-08, -2.3568e-10, -2.3127e-13),
    22: (0.0, 1.2217e-05, -1.3993e-08, 3.0883e-10, -2.0209e-12),
    24: (0.0, -2.6181e-06, 2.1408e-08, 4.9487e-11, -2.761e-13),
}  # fmt: skip


def rows(d3, d12, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.547, 1.8, (1.85505, 23.78)),  # 1
        (35.17, 9.92, (1.59489, 68.62)),
        (179.953, d3, None),
        (64.839, 0.08, (1.5529, 45)),
        (53.749, 1.2, (1.7469, 49.22)),  # 5
        (13.001, 7.345, None),
        (-108.03, 0.9, (1.80932, 39.64)),
        (77.336, 0.5, None),
        (32.112, 3.34, (1.85505, 23.78)),
        (-94.043, 0.985, None),  # 10
        (-34.369, 0.9, (1.81081, 40.73)),
        (-151.071, d12, None),
        (158.641, 2.409, (1.59412, 67.02)),
        (-38.959, 2.5, None),
        (0.0, 1.5, None),  # 15: stop
        (18.534, 4.0, (1.59489, 68.62)),
        (35.447, 3.042, None),
        (-59.987, 0.8, (1.91048, 31.31)),
        (19.94, 2.04, (1.56605, 60.83)),
        (45.432, 2.267, None),  # 20
        (31.711, 5.269, (1.6998, 55.46)),
        (-21.394, d22, None),
        (88.321, 0.8, (1.59412, 67.02)),
        (29.44, d24, None),
        (0.0, 0.8, (1.51872, 64.2)),  # 25
        (0.0, d26, None),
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
