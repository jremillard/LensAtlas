"""US10261292B2/example-5: zoom lens, 19 elements, 51.6 to 120 mm, f/4.5 to 5.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d13, d18, d33
    1: (51.6, 4.5, 15.95, 3.13, 34.86, 38.578826),
    2: (75.0, 4.95, None, 11.86, 19.77, 44.950323),
    3: (120.0, 5.68, 6.885, 20.49, 0.98, 55.137838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 4.66545e-06, 2.95477e-10, -1.58425e-12, 3.14972e-16),
    6: (-1.0, -6.8586e-07, -9.09798e-10, -7.61112e-12, 1.75584e-14),
    9: (-1.0, -9.29035e-07, -1.42403e-10, 3.682e-12, -6.17569e-15),
}  # fmt: skip


def rows(d13, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.37, 1.77, (1.58913, 61.22)),  # 1
        (25.55, 0.14, (1.56093, 36.64)),
        (22.64, 10.45, None),
        (33.65, 4.2, (1.78472, 25.64)),
        (108.02, 5.95, None),  # 5
        (-72.08, 0.14, (1.56093, 36.64)),
        (-71.27, 1.26, (1.801, 34.92)),
        (110.38, 2.3, None),
        (44.75, 4.9, (1.62299, 58.12)),
        (-86.43, 0.07, None),  # 10
        (68.16, 1.29, (1.79504, 28.69)),
        (22.79, 5.25, (1.56883, 56)),
        (-263.29, d13, None),
        (-113.39, 1.01, (1.6968, 55.52)),
        (33.66, 3.15, (1.80809, 22.74)),  # 15
        (86.78, 1.26, None),
        (-92.18, 1.01, (1.59319, 67.9)),
        (88.17, d18, None),
        (0.0, 1.05, None),  # 19: stop
        (32.69, 2.8, (1.49782, 82.57)),  # 20
        (-76.88, 0.07, None),
        (34.97, 3.5, (1.49782, 82.57)),
        (-47.1, 0.99, (1.902, 25.26)),
        (171.3, 12.37, None),
        (45.45, 3.15, (1.902, 25.26)),  # 25
        (-29.37, 1.05, (1.741, 52.77)),
        (75.5, 2.46, None),
        (-142.87, 1.05, (2.00069, 25.46)),
        (28.85, 2.52, None),
        (41.95, 3.15, (1.85026, 32.35)),  # 30
        (-51.42, 5.44, None),
        (-19.72, 0.99, (1.79504, 28.69)),
        (-41.86, d33, None),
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
