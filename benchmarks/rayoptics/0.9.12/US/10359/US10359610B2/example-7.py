"""US10359610B2/example-7: zoom lens, 23 elements, 7.834 to 173.137 mm, f/1.85 to 2.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, d10, d17, d20, d23
    1: (7.834, 1.85, 0.4, 0.4, 80.708, 2.255),
    2: (15.587, 1.85, 19.457, 2.803, 31.896, 9.537),
    3: (31.01, 1.85, 38.284, 3.305, 13.993, 12.535),
    4: (173.137, 2.76, 59.142, 3.866, 1.119, 0.368),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (0.0, 0.0, 7.2556854e-07, -2.4332337e-08, -2.5494577e-10, 2.8293484e-11, -2.2246814e-13, -9.461546e-15, 1.4267474e-16),
    7: (0.0, 6.3228002e-21, 3.0665672e-06, -1.021005e-07, -2.01294e-09, 1.3530987e-10, -5.2868081e-13, -4.8955246e-14, 6.4920629e-16),
    10: (0.0, 0.0, 1.6146392e-06, -5.6233819e-08, -1.9512702e-09, 1.1394731e-10, -1.846838e-13, -5.8070756e-14, 7.8878727e-16),
    12: (0.0, -6.5166171e-20, -1.0780988e-05, -1.5780931e-06, 6.6014912e-07, -8.1447466e-08, -6.4325389e-10, 6.4615205e-10, -3.0051928e-11),
    32: (0.0, 5.5170068e-22, 3.3850602e-06, -5.5751013e-10, -1.418695e-09, -2.456562e-10, 2.1655033e-11, 4.5769735e-13, -3.533204e-14),
}  # fmt: skip


def rows(d10, d17, d20, d23):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-387.56497, 1.8, (1.8061, 33.27)),  # 1
        (108.3205, 3.402, None),
        (143.51818, 9.107, (1.48749, 70.24)),
        (-223.78239, 0.12, None),
        (144.15046, 6.905, (1.43387, 95.18)),  # 5
        (-428.79442, 5.986, None),
        (102.77162, 9.695, (1.43387, 95.18)),
        (-436.40154, 0.834, None),
        (88.92326, 5.077, (1.7725, 49.6)),
        (324.45503, d10, None),  # 10
        (187.95959, 0.8, (2.001, 29.13)),
        (15.99017, 5.417, None),
        (-37.37361, 0.8, (1.7725, 49.6)),
        (39.7066, 0.12, None),
        (31.55908, 6.894, (1.74077, 27.79)),  # 15
        (-16.58029, 0.8, (1.755, 52.32)),
        (75.43441, d17, None),
        (59.6339, 5.668, (1.6727, 32.1)),
        (-16.99104, 0.8, (1.85025, 30.05)),
        (-57.75344, d20, None),  # 20
        (-36.5708, 0.81, (1.6516, 58.55)),
        (61.78716, 2.516, (1.74077, 27.79)),
        (-598.61946, d23, None),
        (0.0, 1.6, None),  # 24: stop
        (569.91077, 3.761, (1.7725, 49.6)),  # 25
        (-46.3901, 0.12, None),
        (47.97805, 6.869, (1.497, 81.54)),
        (-41.86121, 0.83, (1.5449, 25.24)),
        (-33.9161, 0.8, (1.883, 40.76)),
        (-169.7903, 34.0, None),  # 30
        (-598.98461, 4.495, (1.48749, 70.24)),
        (-30.57942, 0.194, None),
        (50.76038, 6.297, (1.48749, 70.24)),
        (-28.93711, 0.8, (1.883, 40.76)),
        (72.76787, 0.648, None),  # 35
        (149.59005, 0.8, (1.85025, 30.05)),
        (37.20771, 3.01, (1.66672, 48.32)),
        (140.54494, 0.12, None),
        (38.04063, 4.179, (1.56384, 60.67)),
        (-78.57244, 5.8, None),  # 40
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.259, None),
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
