"""US9128273B2/example-1: compact camera zoom at five positions. RayOptics 0.9.12."""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from scipy.optimize import brentq

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d18
    "wide": (5.15, 3.24, 32.91, 0.35, 12.34, 5.75, 2.88),
    "middle": (13.89, 4.14, 15.44, 5.48, 4.42, 8.21, 5.37),
    "tele": (38.80, 7.00, 5.70, 8.53, 0.70, 23.34, 2.42),
    "zoom4": (7.29, 3.57, 26.49, 1.59, 8.45, 6.24, 4.09),
    "zoom5": (30.65, 6.06, 7.21, 8.23, 1.73, 19.10, 2.51),
}
IMAGE_HEIGHTS = {"wide": 3.33, "middle": 3.84, "tele": 3.88}

ASPHERES = {  # K, A4, A6, A8
    11: (-7.30686e-01, -1.41734e-04, -2.78678e-05, -1.53266e-06),
    12: (-2.51101e00, 2.11418e-04, -5.24388e-05, 0.0),
}


def rows(d3, d9, d16, d18):
    """Surface number: radius (0 is flat), thickness, (index, Abbe number)."""
    return {
        1: (15.849, 0.50, (1.95906, 17.5)),
        2: (11.331, 2.40, (1.88300, 40.8)),
        3: (76.277, d3, None),
        4: (104.702, 0.40, (1.88300, 40.8)),
        5: (5.139, 2.50, None),
        6: (-13.411, 0.40, (1.77250, 49.6)),
        7: (51.374, 0.10, None),
        8: (12.872, 1.10, (1.95906, 17.5)),
        9: (115.965, d9, None),
        10: (0.0, -0.40, None),
        11: (4.548, 1.55, (1.76802, 49.2)),
        12: (-38.972, 0.20, None),
        13: (0.0, 0.00, None),
        14: (5.907, 0.40, (1.92286, 18.9)),
        15: (3.299, 1.00, None),
        16: (0.0, d16, None),
        17: (10.381, 1.75, (1.60311, 60.6)),
        18: (76.104, d18, None),
        19: (0.0, 1.00, (1.51633, 64.1)),
        20: (0.0, 1.00, None),
    }


def build(table, first=1, last=20, stop=10, epd=0.1, angle=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number in range(first, last + 1):
        radius, thickness, glass = table[number]
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == stop:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def height(opm, angle):
    fld = opm["optical_spec"]["fov"].fields[1]
    fld.y = angle
    fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
    ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
    return abs(float(ray[-1][0][1]))


out = {}
for name, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd=focal / f_number, angle=angle)
    f = first_order(lens).efl
    out[f"f_{name}"] = f
    # Without the glass block, the paraxial focus is the back focus in air.
    out[f"bf_{name}"] = first_order(build(rows(*spaces), last=18)).bfl
    if name in IMAGE_HEIGHTS:
        wanted = IMAGE_HEIGHTS[name]
        real = brentq(lambda a: height(lens, a) - wanted, 0.5 * angle, 1.25 * angle)
        out[f"dist_{name}"] = 100 * (wanted / (f * math.tan(math.radians(real))) - 1)

table = rows(*POSITIONS["wide"][3:])
for unit, (first, last) in enumerate(((1, 3), (4, 9), (11, 15), (17, 18)), start=1):
    out[f"f_unit{unit}"] = first_order(build(table, first, last, stop=first)).efl
print(json.dumps(out))
