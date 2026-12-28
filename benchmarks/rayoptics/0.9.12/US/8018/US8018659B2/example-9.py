"""US8018659B2/example-9: zoom lens, 14 elements, 6.053 to 29.959 mm, f/3.73 to 5.9. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d14, d15, d21, d23
    1: (6.05257, 3.7268, 36.7, 0.59951, 8.96358, 6.84353, 3.78753, 5.1412),
    2: (13.53379, 4.135, 15.5, 5.55504, 4.00669, 5.63867, 3.73038, 6.40501),
    3: (29.9589, 5.9, 7.0, 8.16832, 1.39485, 1.19768, 12.57587, 1.99875),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.028, -1.0789e-05, 6.7761e-08, -1.1595e-09),
    11: (-0.8917, 5.5318e-05, 1.1312e-05, -1.5162e-07),
    16: (-0.6055, 2.0776e-04, 2.3572e-06, 1.7315e-06),
    17: (-0.8693, 4.6319e-04, -3.8045e-06, 2.8622e-06),
    22: (-0.6715, -9.5864e-05, 1.1837e-06, -7.0698e-08),
}  # fmt: skip


def rows(d9, d14, d15, d21, d23):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (183.3282, 1.0, (2.00069, 25.46)),  # 1
        (12.9429, 2.2, None),
        (0.0, 9.5, (2.14352, 17.77)),
        (0.0, 0.2, None),
        (31.8226, 2.1, (1.7432, 49.34)),  # 5
        (-27.8686, 0.15, None),
        (25.7898, 0.1, (1.66, 20)),
        (14.2746, 2.0, (1.8061, 40.92)),
        (-57.4157, d9, None),
        (-305.8191, 0.5, (1.83481, 42.71)),  # 10
        (12.1796, 1.2, None),
        (-14.24, 0.5, (1.83481, 42.71)),
        (8.2434, 1.3, (1.94595, 17.98)),
        (39.4168, d14, None),
        (0.0, d15, None),  # 15: stop
        (7.6683, 2.3, (1.8061, 40.92)),
        (-33.7722, 0.15, None),
        (8.7575, 2.4, (1.6968, 55.53)),
        (-9.0483, 0.2, (1.66, 20)),
        (-18.2673, 0.5, (2.095, 29.4)),  # 20
        (5.4018, d21, None),
        (10.1788, 1.6, (1.5254, 56.25)),
        (42.8427, d23, None),
        (18.789, 0.6, (2.095, 29.4)),
        (8.715, 2.3, (1.51742, 52.43)),  # 25
        (-33.205, 1.0, None),
        (0.0, 0.8675, (1.51633, 64.14)),
        (0.0, 0.9995, None),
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
