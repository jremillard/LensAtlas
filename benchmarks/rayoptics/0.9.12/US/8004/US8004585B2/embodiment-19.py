"""US8004585B2/embodiment-19: zoom lens, 19 elements, 12.4 to 58.001 mm, f/3.39 to 5.8. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d21, d31
    1: (12.4002, 3.38665, 44.3351, 0.3, 10.7089, 2.4246, 3.8922, 14.947551),
    2: (26.8121, 4.60269, None, 11.9797, 5.0772, 2.4406, 0.2, 25.622269),
    3: (58.0013, 5.8013, None, 24.2009, 1.1, 3.2246, 0.2, 37.549158),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 7.39867e-05, 6.02754e-07, -2.24402e-08, 5.25424e-10),
    16: (0.0, 1.84273e-05, 3.35332e-07, -2.8843e-08, 6.9752e-10),
    22: (-1.12797, 2.54429e-05, -9.39921e-08, 1.65281e-09, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d21, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (88.264, 1.2, (1.84666, 23.8)),  # 1
        (43.5028, 0.01, (1.56732, 42.8)),
        (43.5028, 4.9946, (1.62299, 58.1)),
        (413.5756, 0.1, None),
        (39.7223, 4.3083, (1.72916, 54.7)),  # 5
        (147.5805, d6, None),
        (38.982, 0.7, (1.883, 40.8)),
        (8.8012, 4.9446, None),
        (-23.63, 0.7, (1.83481, 42.7)),
        (11.2319, 0.01, (1.56732, 42.8)),  # 10
        (11.2319, 4.4163, (1.86818, 26.1)),
        (-15.5065, 0.5594, None),
        (-10.5964, 1.0, (1.8047, 41)),
        (-37.0335, d14, None),
        (48.8452, 1.5, (1.66547, 55.2)),  # 15
        (-28.6424, d16, None),
        (0.0, 1.5, None),  # 17: stop
        (12.1145, 3.0102, (1.48749, 70.4)),
        (206.8252, 0.01, (1.56732, 42.8)),
        (206.8252, 0.6, (1.8061, 33.3)),  # 20
        (13.739, d21, None),
        (10.2529, 3.6469, (1.60602, 57.4)),
        (-35.7265, 0.1, None),
        (35.2188, 0.9998, (1.83046, 28.8)),
        (11.7324, 5.7056, None),  # 25
        (42.3409, 6.0388, (1.48749, 70.4)),
        (-8.1466, 0.01, (1.56732, 42.8)),
        (-8.1466, 0.7, (1.8042, 46.5)),
        (-51.3247, 0.1, None),
        (38.6742, 2.0617, (1.84666, 23.8)),  # 30
        (-187.3781, d31, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
