"""US10955644B2/example-7: zoom lens, 21 elements, 102.59 to 394.28 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d10, d25, d28, d31, d36
    1: (102.59, 4.6, 3.0, 83.39, 6.02, 28.54, 10.29, 29.91),
    2: (201.16, 4.6, 48.0, 38.39, 9.58, 21.42, 13.85, 29.89),
    3: (394.28, 4.6, 84.89, 1.5, 3.0, 20.93, 20.92, 29.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -7.33808e-07, 8.57504e-09, -5.7995e-12),
    24: (0.0, -1.36872e-05, 1.75165e-09, -7.90166e-12),
}  # fmt: skip


def rows(d5, d10, d25, d28, d31, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (152.378, 11.16, (1.43875, 94.66)),  # 1
        (-785.028, 0.2, None),
        (107.267, 3.67, (1.834, 37.16)),
        (72.391, 14.2, (1.43875, 94.66)),
        (604.702, d5, None),  # 5
        (-1338.874, 2.2, (1.497, 81.54)),
        (37.645, 7.5, (1.85478, 24.8)),
        (49.297, 4.93, None),
        (-120.261, 1.8, (1.72916, 54.68)),
        (205.458, d10, None),  # 10
        (56.079, 6.68, (1.70154, 41.24)),
        (-596.574, 2.18, None),
        (32.396, 6.8, (1.497, 81.54)),
        (231.943, 2.51, None),
        (0.0, 2.06, None),  # 15: stop
        (-2717.224, 3.43, (2.001, 29.13)),
        (24.925, 9.01, (1.497, 81.54)),
        (-130.226, 4.0, None),
        (-149.974, 3.6, (1.801, 34.97)),
        (-25.965, 1.15, (1.72916, 54.68)),  # 20
        (286.035, 1.0, None),
        (-162.449, 1.15, (1.788, 47.37)),
        (76.64, 3.5, None),
        (27.617, 6.5, (1.61881, 63.85)),
        (-51.577, d25, None),  # 25
        (116.518, 1.0, (1.6968, 55.53)),
        (18.394, 2.08, (1.8081, 22.76)),
        (23.229, d28, None),
        (329.309, 2.0, (1.72825, 28.46)),
        (-111.463, 1.0, (1.7725, 49.6)),  # 30
        (38.131, d31, None),
        (67.421, 4.5, (1.8081, 22.76)),
        (-42.397, 0.2, None),
        (-62.211, 3.6, (1.84666, 23.78)),
        (-24.445, 1.5, (1.94595, 17.98)),  # 35
        (-419.264, d36, None),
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
