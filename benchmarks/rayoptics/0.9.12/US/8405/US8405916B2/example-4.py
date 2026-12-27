"""US8405916B2/example-4: zoom lens, 19 elements, 7.28 to 181.8 mm, f/1.87 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d7, d14, d15, d22, d29, d34, d36
    1: (7.28, 1.87, 0.96, 37.63, 16.62, 1.38, 7.06, 12.36, 2.022351),
    2: (42.18, 3.6, 32.79, 6.06, 8.84, 8.91, 7.46, 24.55, 2.013143),
    3: (181.8, 4.0, 49.28, 1.87, 1.85, 3.59, 28.31, 7.92, 1.991653),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    9: (0.158596, -5.0334e-06, -1.52844e-05, -1.52001e-06, -4.34671e-07, 1.28093e-07, -3.26381e-09, -2.15316e-09, 1.34387e-10, 1.19646e-11, -1.07687e-12),
    16: (-0.588182, 3.62048e-06, 1.15453e-05, 6.89563e-07, -9.22663e-08, 1.51516e-08, -2.97068e-10, -1.04719e-10, 9.73227e-12, -1.02623e-14, -1.49298e-14),
    18: (-9.71005, -1.90717e-06, 2.26524e-05, 3.29802e-07, -3.82726e-07, 4.33775e-08, -4.14006e-09, 1.92989e-10, 9.25422e-12, -1.29387e-12, 4.20947e-14),
    25: (9.64869, -7.96478e-06, 1.23604e-05, -1.02589e-06, 1.06388e-07, 1.45572e-09, 2.13424e-09, -1.16599e-09, 2.03516e-10, -1.49025e-11, 3.6029e-13),
    30: (-0.343086, 1.75381e-05, -3.97247e-06, 4.84244e-07, 3.42025e-08, -1.74013e-08, 2.28673e-09, 5.68158e-12, -1.00956e-11, -7.54153e-13, 8.08762e-14),
}  # fmt: skip


def rows(d7, d14, d15, d22, d29, d34, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.969, 1.7, (2.0033, 28.3)),  # 1
        (59.8, 5.95, (1.43875, 95)),
        (1929.778, 0.1, None),
        (78.7, 3.1, (1.43875, 95)),
        (282.171, 0.1, None),  # 5
        (49.144, 4.95, (1.5924, 68.3)),
        (188.681, d7, None),
        (747.697, 0.85, (1.883, 40.8)),
        (12.33, 7.09, None),
        (-23.196, 2.2, (1.86148, 25.7)),  # 10
        (-14.265, 0.65, (1.741, 52.6)),
        (48.235, 0.87, None),
        (35.878, 2.65, (1.86148, 25.7)),
        (-180.146, d14, None),
        (0.0, d15, None),  # 15: stop
        (15.341, 4.5, (1.816, 46.6)),
        (68.247, 2.56, None),
        (30.516, 1.0, (2.0033, 28.3)),
        (12.334, 1.65, None),
        (16.12, 0.8, (1.80518, 25.4)),  # 20
        (14.257, 4.5, (1.497, 81.5)),
        (-46.529, d22, None),
        (-32.846, 0.8, (1.497, 81.5)),
        (22.339, 0.8, None),
        (64.931, 1.1, (1.94595, 18)),  # 25
        (123.629, 0.73, None),
        (42.256, 3.3, (1.497, 81.5)),
        (-17.288, 0.6, (1.834, 37.2)),
        (-29.58, d29, None),
        (25.967, 1.6, (1.48749, 70.2)),  # 30
        (40.726, 1.5, None),
        (58.176, 3.6, (1.497, 81.5)),
        (-20.415, 0.65, (1.834, 37.2)),
        (-35.332, d34, None),
        (0.0, 2.46, (1.51633, 64.1)),  # 35
        (0.0, d36, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
