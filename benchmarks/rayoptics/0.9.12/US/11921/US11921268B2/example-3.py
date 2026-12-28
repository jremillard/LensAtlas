"""US11921268B2/example-3: zoom lens, 21 elements, 14.95 to 35.87 mm, f/1.61. RayOptics 0.9.12.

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
    1: (14.95, 1.61, 44.71, 1.4, 30.85, 3.44, 18.53),
    2: (21.73, 1.61, 34.26, 25.25, 11.32, 9.13, 8.52),
    3: (35.87, 1.61, 22.42, 49.11, 1.38, 3.45, 0.27),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.14028e-06, -1.80323e-09, 1.4647e-12, -1.10456e-15, 6.41903e-19, -2.26556e-22, 3.48782e-26),
    7: (0.0, -1.56833e-06, 5.06939e-10, -7.56097e-13, 1.03066e-15, -7.63611e-19, 2.72609e-22, -3.17801e-26),
    25: (0.0, 1.36464e-06, 1.60226e-10, -2.45117e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d13, d20, d22, d25):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (596.86, 2.6, (1.804, 46.5)),  # 1
        (33.234, 23.81, None),
        (-90.851, 1.9, (1.76385, 48.5)),
        (89.602, 6.76, None),
        (123.832, 8.31, (1.84669, 23.9)),  # 5
        (-301.475, 6.19, None),
        (121.987, 12.2, (1.59522, 67.7)),
        (-95.365, 8.99, None),
        (730.078, 2.1, (1.80518, 25.4)),
        (56.457, 9.3, (1.43875, 94.7)),  # 10
        (395.149, 0.2, None),
        (116.297, 13.59, (1.713, 54)),
        (-75.558, d13, None),
        (270.893, 1.25, (1.497, 81.5)),
        (42.894, 5.51, None),  # 15
        (-145.148, 1.25, (1.83481, 42.7)),
        (56.512, 5.02, (1.80808, 22.7)),
        (-885.631, 5.77, None),
        (-46.823, 1.25, (1.788, 47.4)),
        (-87.318, d20, None),  # 20
        (-158.552, 1.4, (1.497, 81.5)),
        (559.323, d22, None),
        (0.0, 1.0, None),  # 23: stop
        (76.5, 5.56, (1.8061, 40.9)),
        (-276.286, d25, None),  # 25
        (87.036, 1.5, (2.00069, 25.5)),
        (32.08, 12.48, (1.60738, 56.8)),
        (-123.106, 7.16, None),
        (194.478, 9.5, (1.95906, 17.5)),
        (-43.849, 1.45, (2.00069, 25.5)),  # 30
        (134.901, 8.1, None),
        (87.806, 9.23, (1.57135, 53)),
        (-51.485, 0.25, None),
        (50.586, 7.67, (1.59282, 68.6)),
        (-93.477, 1.25, (1.85478, 24.8)),  # 35
        (30.453, 3.16, None),
        (40.81, 4.64, (1.72916, 54.7)),
        (224.243, 40.52, None),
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
