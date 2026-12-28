"""US9500842B2/example-3: zoom lens, 16 elements, 12.4 to 21.6 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d12, d31
    1: (12.4, 4.1, 60.18, 31.25, 38.82),
    2: (17.0, 4.1, 51.84, 12.68, 47.32),
    3: (21.6, 4.1, 45.05, 2.02, 55.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.63488, -5.92565e-06, -2.22698e-09, -3.52898e-11, 9.36132e-14, -1.13043e-16, 0.0),
    6: (-3.6497, 4.35269e-05, -7.11321e-08, 2.1017e-10, -4.31046e-13, 5.27438e-16, -7.4037e-20),
    31: (-9.1628, 1.13483e-05, -8.65072e-09, 1.70277e-09, -1.34283e-11, 3.8867e-14, 0.0),
}  # fmt: skip


def rows(d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.263, 3.5, (1.883, 40.8)),  # 1
        (33.901, 9.0, None),
        (44.686, 3.5, (1.4971, 81.6)),
        (16.778, 8.5, None),
        (34.094, 2.8, (1.741, 52.6)),  # 5
        (21.772, 7.31, None),
        (58.936, 2.0, (1.497, 81.5)),
        (24.964, 8.61, None),
        (-63.417, 1.8, (1.497, 81.5)),
        (37.699, 3.31, None),  # 10
        (39.346, 6.36, (1.6134, 44.3)),
        (-83.133, d12, None),
        (26.485, 1.0, (1.85026, 32.3)),
        (15.747, 3.2, (1.61293, 37)),
        (7097.12, 5.5, None),  # 15
        (0.0, 1.0, None),
        (0.0, 1.62, None),  # 17: stop
        (133.78, 2.28, (1.51633, 64.1)),
        (-29.972, 1.85, None),
        (-25.907, 2.5, (1.83481, 42.7)),  # 20
        (45.537, 1.34, None),
        (19.321, 2.63, (1.62588, 35.7)),
        (166.683, 0.77, None),
        (30.506, 1.0, (1.83481, 42.7)),
        (12.26, 3.43, (1.497, 81.5)),  # 25
        (43.74, 1.1, None),
        (19.807, 5.03, (1.497, 81.5)),
        (-33.45, 0.1, None),
        (-58.693, 1.09, (1.816, 46.6)),
        (14.771, 5.95, (1.58313, 59.4)),  # 30
        (-40.357, d31, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
