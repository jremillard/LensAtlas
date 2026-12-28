"""US12742951B2/example-4: zoom lens, 30 elements, 15.85 to 115.88 mm, f/2.71 to 3.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d18, d20, d27, d30, d35
    1: (15.85, 2.71, 43.03, 0.2, 0.29, 33.6, 14.09, 14.02),
    2: (45.0, 2.71, 18.21, 8.53, 30.28, 1.2, 14.78, 7.41),
    3: (115.88, 3.65, 7.28, 13.42, 44.33, 2.85, 0.8, 0.8),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (55477.6, -1.71759e-06, 1.0203e-06, -2.35174e-08, 1.94479e-09, -1.24279e-10, 6.51265e-12, -2.69994e-13, 8.28949e-15, -1.52068e-16, -1.35468e-19, 8.26178e-20, -1.86411e-21, 1.7213e-23, -5.54594e-26),
    8: (-1.0962, -3.20833e-07, 5.68866e-07, -1.74657e-09, 2.25662e-10, -1.00123e-11, 8.9279e-15, 1.70258e-14, -7.01507e-16, 1.15929e-17, -7.54486e-20, 0.0, 0.0, 0.0, 0.0),
    21: (-4.2844, -7.48057e-07, 4.94392e-06, -6.83566e-08, -5.7423e-08, 1.8434e-08, -2.83872e-09, 2.55765e-10, -1.33801e-11, 3.6615e-13, -3.77089e-15, 0.0, 0.0, 0.0, 0.0),
    31: (1.6874, -7.46477e-07, -2.62447e-06, 2.77185e-07, -1.07776e-07, 2.23204e-08, -2.88389e-09, 2.42673e-10, -1.28078e-11, 3.45886e-13, 1.80598e-15, -4.91556e-16, 1.78772e-17, -3.47238e-19, 3.56583e-21),
}  # fmt: skip


def rows(d18, d20, d27, d30, d35):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (11251.524, 2.8, (1.801, 35)),  # 1
        (42.409, 27.61, None),
        (-74.779, 2.2, (1.63854, 55.4)),
        (247.388, 0.15, None),
        (160.219, 7.76, (1.95906, 17.5)),  # 5
        (-348.406, 2.3, None),
        (192.665, 12.67, (1.53775, 74.7)),
        (-95.06, 8.73, None),
        (258.088, 10.24, (1.48749, 70.2)),
        (-98.861, 2.1, (1.84666, 23.8)),  # 10
        (-199.624, 0.2, None),
        (142.312, 2.1, (1.80518, 25.4)),
        (56.983, 13.3, (1.43875, 94.7)),
        (-1153.744, 0.26, None),
        (223.62, 6.0, (1.43387, 95.1)),  # 15
        (-301.04, 0.2, None),
        (186.491, 8.39, (1.76385, 48.5)),
        (-142.986, d18, None),
        (238.037, 0.66, (1.43875, 94.7)),
        (126.721, d20, None),  # 20
        (103.714, 1.25, (2.001, 29.1)),
        (24.986, 6.77, None),
        (-39.159, 0.9, (1.59522, 67.7)),
        (32.344, 7.02, (1.85025, 30.1)),
        (-43.506, 1.49, None),  # 25
        (-27.264, 0.9, (1.804, 46.5)),
        (-53.319, d27, None),
        (-33.895, 0.9, (1.603, 65.4)),
        (61.138, 2.31, (1.85478, 24.8)),
        (185.293, d30, None),  # 30
        (70.752, 5.82, (1.90525, 35)),
        (-112.235, 0.2, None),
        (-302.519, 1.2, (1.95375, 32.3)),
        (267.587, 2.18, (1.618, 63.3)),
        (-337.03, d35, None),  # 35
        (0.0, 1.8, None),  # 36: stop
        (156.439, 1.1, (2.001, 29.1)),
        (50.688, 7.99, (1.497, 81.5)),
        (-54.001, 0.2, None),
        (74.805, 8.31, (1.51633, 64.1)),  # 40
        (-50.184, 1.89, (1.83481, 42.7)),
        (344.709, 37.38, None),
        (63.319, 8.06, (1.43875, 94.7)),
        (-47.262, 2.47, None),
        (272.878, 8.36, (1.8081, 22.8)),  # 45
        (-34.074, 1.1, (2.001, 29.1)),
        (-972.762, 0.98, None),
        (195.543, 9.83, (1.51742, 52.4)),
        (-26.917, 1.2, (1.8919, 37.1)),
        (50.707, 1.35, None),  # 50
        (37.878, 11.09, (1.48749, 70.2)),
        (-58.875, 42.26, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
