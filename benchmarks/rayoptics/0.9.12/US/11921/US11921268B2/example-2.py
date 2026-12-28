"""US11921268B2/example-2: zoom lens, 22 elements, 14.5 to 34.79 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d13, d20, d22, d25
    1: (14.5, 1.61, 45.59, 1.4, 30.8, 3.42, 23.32),
    2: (21.08, 1.6, 35.08, 25.23, 11.31, 9.2, 13.21),
    3: (34.79, 1.61, 23.04, 49.07, 1.39, 3.73, 4.76),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.12836e-06, -1.76776e-09, 1.38408e-12, -1.01152e-15, 5.82925e-19, -2.06866e-22, 3.21574e-26),
    7: (0.0, -1.58362e-06, 5.06445e-10, -7.59228e-13, 1.03536e-15, -7.63823e-19, 2.63546e-22, -2.57753e-26),
    25: (0.0, 1.37576e-06, 1.69561e-10, -2.50778e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d13, d20, d22, d25):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (626.011, 2.6, (1.804, 46.5)),  # 1
        (33.348, 23.8, None),
        (-91.114, 1.9, (1.76385, 48.5)),
        (91.114, 6.72, None),
        (123.719, 8.34, (1.84669, 23.9)),  # 5
        (-297.027, 6.16, None),
        (121.194, 12.07, (1.59522, 67.7)),
        (-96.137, 8.78, None),
        (830.479, 2.1, (1.80518, 25.4)),
        (56.47, 9.78, (1.43875, 94.7)),  # 10
        (450.779, 0.2, None),
        (117.313, 13.93, (1.713, 54)),
        (-75.611, d13, None),
        (275.974, 1.25, (1.497, 81.5)),
        (42.408, 5.53, None),  # 15
        (-141.902, 1.25, (1.83481, 42.7)),
        (57.249, 4.55, (1.80808, 22.7)),
        (-805.898, 5.59, None),
        (-46.507, 1.25, (1.788, 47.4)),
        (-86.598, d20, None),  # 20
        (-155.375, 1.4, (1.497, 81.5)),
        (585.907, d22, None),
        (0.0, 1.0, None),  # 23: stop
        (76.224, 5.58, (1.8061, 40.9)),
        (-271.905, d25, None),  # 25
        (644.257, 2.0, (1.85478, 24.8)),
        (35.305, 14.22, (1.64, 60.1)),
        (-147.891, 0.25, None),
        (112.734, 12.38, (1.89286, 20.4)),
        (-35.275, 1.45, (2.001, 29.1)),  # 30
        (6878.325, 4.22, None),
        (81.219, 9.08, (1.43875, 94.7)),
        (-55.361, 0.25, None),
        (42.959, 5.37, (1.497, 81.5)),
        (334.068, 1.25, (1.85478, 24.8)),  # 35
        (31.307, 4.0, None),
        (56.252, 6.02, (1.6516, 58.5)),
        (-85.016, 1.25, (1.92119, 24)),
        (-308.601, 41.51, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
