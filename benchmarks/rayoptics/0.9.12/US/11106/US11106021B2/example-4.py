"""US11106021B2/example-4: zoom lens, 30 elements, 19.904 to 146.298 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33

POSITIONS = {  # focal length, F-number, d18, d20, d29, d32
    1: (19.904, 2.86, 1.5, 1.493, 64.09, 52.724),
    2: (46.795, 2.86, 50.247, 6.843, 9.416, 53.301),
    3: (146.298, 2.86, 86.698, 8.752, 21.406, 2.952),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, 1.506453e-07, -1.5641141e-07, 1.6501598e-09, -3.9701428e-11, 6.9263338e-13, 1.055663e-17, -7.0509369e-17, 5.3287613e-19, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, 0.0, 1.504542e-06, 0.0, -4.1679388e-10, 0.0, -8.9800509e-12, 0.0, 7.0993908e-14, 0.0, -3.2299521e-16, 0.0, 8.7823289e-19, 0.0, -1.4036759e-21, 0.0, 1.2097861e-24, 0.0, -4.3023907e-28),
}  # fmt: skip


def rows(d18, d20, d29, d32):
    """Surfaces 1 to 55: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (212.64499, 6.254, (1.883, 40.76)),  # 1
        (74.86592, 23.869, None),
        (-627.85865, 3.3, (1.734, 51.47)),
        (415.23299, 11.658, None),
        (-188.89629, 6.507, (1.53775, 74.7)),  # 5
        (120.9898, 15.785, (1.9165, 31.6)),
        (-1261.04953, 2.372, None),
        (341.4232, 14.141, (1.43875, 94.94)),
        (-172.58167, 13.476, None),
        (196.2751, 16.727, (1.497, 81.54)),  # 10
        (-142.13691, 0.746, None),
        (-133.96197, 3.835, (1.8515, 40.78)),
        (115.40048, 15.239, (1.497, 81.54)),
        (-398.54695, 5.967, None),
        (476.04931, 13.278, (1.53775, 74.7)),  # 15
        (-156.68439, 0.2, None),
        (138.72598, 15.823, (1.497, 81.54)),
        (-263.84403, d18, None),
        (366.9936, 2.977, (1.497, 81.54)),
        (-561.66067, d20, None),  # 20
        (226.22641, 2.545, (1.53775, 74.7)),
        (27.32961, 10.437, None),
        (-42.81716, 1.2, (2.001, 29.13)),
        (205.22485, 2.383, None),
        (-107.19469, 6.281, (1.76182, 26.52)),  # 25
        (-32.33119, 2.429, (1.76385, 48.49)),
        (-82.93832, 0.83, None),
        (164.41669, 5.23, (1.83481, 42.72)),
        (-80.33728, d29, None),
        (-52.83733, 1.31, (1.497, 81.54)),  # 30
        (1463.88443, 1.966, (1.84666, 23.83)),
        (-302.51705, d32, None),
        (0.0, 1.167, None),  # 33: stop
        (118.97527, 3.83, (1.91082, 35.25)),
        (-331.8589, 1.578, None),  # 35
        (-104.55957, 3.0, (1.76182, 26.52)),
        (-211.2807, 9.936, None),
        (60.09505, 5.271, (1.65844, 50.88)),
        (0.0, 1.417, None),
        (42.26187, 10.113, (1.43875, 94.94)),  # 40
        (-78.18443, 2.059, (1.95375, 32.32)),
        (56.33405, 4.832, None),
        (-226.3306, 6.273, (1.80518, 25.43)),
        (-36.25955, 1.41, (1.804, 46.58)),
        (-107.11379, 0.2, None),  # 45
        (64.2122, 7.806, (1.48749, 70.24)),
        (-64.2122, 0.2, None),
        (53.82475, 1.973, (1.91082, 35.25)),
        (20.50244, 14.037, (1.497, 81.54)),
        (-41.82031, 1.601, (1.90043, 37.37)),  # 50
        (57.48527, 0.615, None),
        (48.65119, 3.313, (1.84666, 23.83)),
        (240.54111, 3.0, None),
        (0.0, 5.09, (1.51633, 64.14)),
        (0.0, 53.873, None),  # 55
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
