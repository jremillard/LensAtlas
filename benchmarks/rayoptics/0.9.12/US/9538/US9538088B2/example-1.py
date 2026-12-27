"""US9538088B2/example-1: zoom lens, 16 elements, 16.48 to 67.9 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d18, d25, d27, d29
    1: (16.48, 4.12, 1.0, 12.717, 5.025, 5.437, 4.563, 14.754),
    2: (35.0, 4.12, 13.861, 5.608, 2.073, 3.829, 6.171, 28.957),
    3: (67.9, 4.12, 28.117, 1.6, 1.001, 2.502, 7.498, 41.773),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.7003e-05, 2.9207e-07, -1.4891e-09, 2.4818e-12),
    7: (0.0, -2.2803e-05, 9.2713e-08, 3.8834e-09, 0.0),
    12: (0.0, -3.3902e-05, 1.4348e-07, -6.1643e-09, 4.7703e-11),
    19: (-7.4971, -5.5873e-05, 2.2331e-07, -1.6262e-09, 9.6401e-12),
    26: (0.0, -2.8193e-05, 2.6882e-07, -2.6307e-09, 0.0),
    27: (-0.22886, -4.4572e-05, 8.5447e-08, -5.6155e-10, -1.2462e-11),
}  # fmt: skip


def rows(d5, d12, d18, d25, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (84.34, 1.5, (1.84666, 23.78)),  # 1
        (49.538, 4.58, (1.62041, 60.34)),
        (176.09, 0.2, None),
        (46.598, 4.41, (1.72916, 54.67)),
        (155.0, d5, None),  # 5
        (74.934, 1.3, (1.85135, 40.1)),
        (11.384, 5.29, None),
        (-96.216, 0.8, (1.834, 37.35)),
        (14.921, 4.42, (1.84666, 23.78)),
        (-32.137, 0.55, None),  # 10
        (-20.465, 0.8, (1.8208, 42.71)),
        (-64.006, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (22.009, 0.8, (1.90366, 31.31)),
        (13.031, 4.25, (1.7433, 49.22)),  # 15
        (-54.421, 1.41, None),
        (-15.55, 0.8, (1.80611, 40.73)),
        (-39.947, d18, None),
        (63.402, 3.49, (1.6935, 53.2)),
        (-19.063, 0.25, None),  # 20
        (134.77, 0.8, (1.91082, 35.25)),
        (18.387, 4.19, (1.497, 81.61)),
        (-33.222, 1.0, None),
        (41.268, 2.02, (1.618, 63.4)),
        (-750.0, d25, None),  # 25
        (-242.5, 0.9, (1.6935, 53.2)),
        (15.504, d27, None),
        (34.502, 3.16, (1.51742, 52.15)),
        (-150.0, d29, None),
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
