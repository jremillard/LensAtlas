"""US9122044B2/example-7: zoom lens, 12 elements, 18.48 to 53.21 mm, f/3.63 to 5.28. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d22, d24
    1: (18.48, 3.63, 1.43, 15.13, 3.8, 16.39, 2.401516),
    2: (31.36, 4.4, 13.33, 7.07, 3.92, 24.0, 2.399746),
    3: (53.21, 5.28, 25.41, 1.29, 4.49, 32.84, 2.39304),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 1.0102082e-03, -3.8925726e-04, 1.2242424e-04, -1.4420423e-05, 5.2890661e-08, 5.360819e-08, 2.893586e-09, -7.9024327e-11, -1.9222493e-11, -1.6371819e-12, -3.3744816e-14, -3.9918186e-15, -9.220837e-16, -7.6456981e-17, -1.6254095e-17, 5.6025146e-18, 6.4357006e-19, -6.7701311e-20),
    7: (0.0, 5.9068622e-04, -1.3371027e-04, 4.2667732e-05, -2.0918726e-06, -7.2749768e-07, 9.2487643e-09, 8.643618e-09, 6.601375e-10, -2.5518961e-11, -1.1351563e-11, -1.2245805e-12, -1.3060011e-14, 1.2101578e-14, 1.9910429e-15, 1.0135713e-16, -1.7224317e-17, -3.0595914e-18, 2.2932596e-19),
    11: (0.0, 1.159714e-04, 1.5094353e-05, 4.8507159e-05, -7.6777603e-06, -1.7741517e-06, 9.2533886e-07, -1.0316583e-07, 2.4425655e-09, -9.8915775e-10, 1.3258136e-11, 3.1493627e-11, 3.7348759e-12, -3.3457532e-13, -7.6631282e-14, -1.5162698e-14, 2.1742355e-16, 5.9785644e-16, -4.2111975e-17),
    12: (0.0, 1.1846115e-04, 2.2652795e-04, -4.6507331e-05, 2.8974155e-05, -5.7686199e-06, 2.7110847e-07, -7.5435378e-09, 1.9722018e-08, -3.2058152e-10, -4.9620276e-10, -7.1900725e-11, 7.3126802e-12, 6.058009e-12, -8.06183e-13, -1.7700611e-14, -1.1351374e-15, 1.3699774e-15, -8.326506e-17),
    16: (0.0, 1.5672338e-04, 1.7982567e-04, -2.1396448e-05, 6.4438589e-07, 5.173676e-08, 6.6173734e-10, -8.8196652e-11, -1.9259506e-11, -3.3698957e-12, -6.5545028e-13, -1.2133449e-13, -4.6616864e-16, -3.409983e-15, 1.501791e-15, 8.6804356e-16, 1.2102591e-16, -7.9687743e-18, 8.9949014e-18),
    17: (0.0, 3.2886829e-04, 1.2160685e-04, -1.6799742e-05, 8.9692807e-07, -8.2833912e-09, -3.8091247e-10, 3.3988845e-12, -1.0650145e-13, -6.1680856e-13, -2.5410793e-13, -5.7645703e-14, -1.9343637e-14, -2.0193048e-15, -1.0909838e-15, 2.7501121e-16, 1.3604993e-16, 5.0560153e-18, -3.969518e-19),
}  # fmt: skip


def rows(d3, d9, d17, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.7063, 1.36, (1.92286, 18.9)),  # 1
        (34.9993, 5.85, (1.83481, 42.73)),
        (179.803, d3, None),
        (127.8226, 1.0, (1.82001, 44.65)),
        (10.7854, 4.5, None),  # 5
        (-64.9977, 1.05, (1.69098, 52.95)),
        (65.1844, 1.0, None),
        (19.9804, 2.3, (1.92286, 18.9)),
        (42.4419, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (15.1987, 2.4, (1.80348, 40.44)),
        (52.8491, 1.96, None),
        (-443.6745, 0.71, (1.67998, 33.13)),
        (12.2454, 4.0, (1.497, 81.54)),
        (-12.7839, 2.58, None),  # 15
        (-28.8037, 1.0, (1.51999, 51.25)),
        (38.0006, d17, None),
        (53.32, 2.7, (1.73832, 53.78)),
        (-26.0258, 3.95, None),
        (-20.3176, 0.81, (1.92001, 34.6)),  # 20
        (53.6044, 3.85, (1.61734, 36.45)),
        (-24.2759, d22, None),
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, d24, None),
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
print(json.dumps(out))
