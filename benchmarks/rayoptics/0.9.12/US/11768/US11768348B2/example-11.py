"""US11768348B2/example-11: zoom lens, 26 elements, 10 to 799.97 mm, f/1.8 to 4.2. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d14, d21, d28, d30
    1: (10.0, 1.8, 28.81, 2.7, 288.09, 4.1, 11.76),
    2: (89.73, 1.8, 3.51, 139.21, 114.84, 6.84, 45.76),
    3: (799.97, 4.2, 0.39, 176.67, 2.91, 6.84, 120.23),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-457.299, 9.54749e-07, -3.59161e-10, 1.80055e-13),
    22: (13.5216, -4.61173e-07, 4.52239e-13, -5.28204e-15),
}  # fmt: skip


def rows(d14, d21, d28, d30):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (790.57847, 6.0, (1.78, 35)),  # 1
        (286.92848, 6.50183, None),
        (383.28258, 9.74832, (1.43387, 95.1)),
        (748.63368, 0.2, None),
        (503.37189, 6.0, (1.75, 38.7)),  # 5
        (350.15087, 0.79177, None),
        (313.98012, 19.55003, (1.43387, 95.1)),
        (-4785.35686, 34.30338, None),
        (297.16324, 22.39834, (1.43387, 95.1)),
        (-2589.27209, 0.25, None),  # 10
        (273.04684, 20.24743, (1.43387, 95.1)),
        (19706.34491, 1.2, None),
        (197.86162, 12.35525, (1.496999, 81.54)),
        (356.57017, d14, None),
        (485.9416, 2.35, (1.882997, 40.76)),  # 15
        (52.73191, 8.46075, None),
        (-157.59273, 1.45, (1.816, 46.62)),
        (38.0899, 10.29119, (1.808095, 22.76)),
        (-193.4536, 3.78132, None),
        (-51.06655, 2.0, (1.696797, 55.53)),  # 20
        (671.69351, d21, None),
        (510.14056, 12.47239, (1.603112, 60.64)),
        (-104.04262, 1.29103, None),
        (178.756, 13.08137, (1.496999, 81.54)),
        (-142.39939, 5.7914, None),  # 25
        (-145.7779, 2.5, (1.78, 35)),
        (97.47668, 10.49747, (1.496999, 81.54)),
        (32141.35787, d28, None),
        (235.85666, 14.10652, (1.618, 63.33)),
        (-96.38872, d30, None),  # 30
        (0.0, 4.90749, None),  # 31: stop
        (-72.13544, 1.8, (1.816, 46.62)),
        (60.43089, 5.13557, (1.808095, 22.76)),
        (-237.28216, 7.55722, None),
        (-28.78125, 1.49977, (1.816, 46.62)),  # 35
        (72.49578, 10.08032, (1.548141, 45.79)),
        (-28.55262, 16.01812, None),
        (194.31854, 9.07524, (1.531717, 48.84)),
        (-44.35136, 1.49161, None),
        (-104.49421, 1.5, (1.882997, 40.76)),  # 40
        (50.24421, 8.69548, (1.518229, 58.9)),
        (-42.76309, 0.49453, None),
        (151.55145, 6.51018, (1.496999, 81.54)),
        (-36.61436, 1.5, (1.882997, 40.76)),
        (-449.26887, 1.00055, None),  # 45
        (79.39231, 5.7326, (1.522494, 59.84)),
        (-95.94112, 10.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.14)),
        (0.0, 13.35, None),  # 50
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
