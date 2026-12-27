"""US11988821B2/example-5: zoom lens, 28 elements, 19.703 to 44.942 mm, f/2.75 to 2.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, d18, d27, d29, d35
    1: (19.703, 2.75, 0.929, 3.905, 26.578, 21.463),
    2: (44.942, 2.76, 48.517, 1.402, 1.443, 1.513),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 1.0978749e-05, -1.6527791e-08, 2.798232e-11, -3.8603815e-14, 4.0496039e-17, -3.0175474e-20, 1.4983312e-23, -4.4255886e-27, 5.9102577e-31),
    3: (0.0, -9.8731224e-06, 1.354476e-09, 1.9209531e-11, -1.1730632e-13, 3.635884e-16, -6.7222309e-19, 7.3935515e-22, -4.474006e-25, 1.1479896e-28),
    13: (0.0, 6.1102194e-07, -4.6784885e-10, 2.7047527e-12, -8.6325312e-15, 1.5687743e-17, -1.3416789e-20, -1.1246813e-24, 1.0243312e-26, -5.0939984e-30),
    31: (0.0, -3.1382746e-07, -2.0687752e-09, 4.8699527e-11, -5.5257409e-13, 3.801158e-15, -1.5984094e-17, 4.0166727e-20, -5.5303305e-23, 3.204228e-26),
}  # fmt: skip


def rows(d18, d27, d29, d35):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 2.4, (1.801, 34.97)),  # 1
        (39.66847, 10.001, None),
        (39.08885, 1.8, (1.90366, 31.31)),
        (31.81941, 14.693, None),
        (-458.24023, 1.8, (1.734, 51.47)),  # 5
        (66.20438, 9.335, None),
        (-61.9094, 1.81, (1.48749, 70.24)),
        (82.55513, 6.741, (1.673, 38.26)),
        (-292.73342, 0.5, None),
        (159.48568, 6.326, (1.8, 29.84)),  # 10
        (-134.3033, 2.943, None),
        (460.3639, 4.512, (1.437, 95.1)),
        (-144.01381, 11.086, None),
        (150.39872, 1.65, (1.84666, 23.78)),
        (57.49082, 12.396, (1.437, 95.1)),  # 15
        (-87.58837, 1.864, None),
        (301.07921, 7.549, (1.53775, 74.7)),
        (-74.75286, d18, None),
        (60.25169, 1.0, (1.6516, 58.55)),
        (28.67269, 5.703, None),  # 20
        (-1208.05232, 1.0, (1.744, 44.79)),
        (58.58766, 0.121, None),
        (41.46357, 4.549, (1.75575, 24.71)),
        (-526.06957, 1.0, (1.801, 34.97)),
        (172.32238, 3.529, None),  # 25
        (-43.81837, 1.0, (1.816, 46.62)),
        (-2138.3729, d27, None),
        (361.49807, 3.177, (1.497, 81.54)),
        (-83.4558, d29, None),
        (0.0, 1.0, None),  # 30: stop
        (65.31404, 6.352, (1.68893, 31.07)),
        (-77.20838, 0.401, None),
        (206.21708, 7.7, (1.48749, 70.24)),
        (-36.07618, 1.17, (1.881, 40.14)),
        (392.06132, d35, None),  # 35
        (562.77885, 4.297, (1.5186, 69.89)),
        (-78.39268, 0.119, None),
        (58.83596, 1.26, (1.66382, 27.35)),
        (35.6014, 10.009, (1.59522, 67.73)),
        (-102.65874, 1.731, None),  # 40
        (66.92332, 6.898, (1.53775, 74.7)),
        (-59.53867, 1.17, (1.881, 40.14)),
        (39.24449, 2.39, None),
        (62.6871, 9.129, (1.497, 81.54)),
        (-34.21567, 0.801, None),  # 45
        (-32.31906, 1.0, (1.834, 37.17)),
        (-238.42173, 1.7, None),
        (3405.18374, 1.1, (1.91082, 35.25)),
        (33.46323, 9.436, (1.6727, 32.1)),
        (-71.78019, 2.0, None),  # 50
        (0.0, 2.62, (1.5168, 64.2)),
        (0.0, 36.115, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
