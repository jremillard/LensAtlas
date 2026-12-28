"""US8456751B2/table-2: zoom lens, 12 elements, 8.6 to 15.01 mm, f/4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d9, d23
    1: (8.6, 4.05, 87.5, 13.19, 39.99),
    2: (11.44, 4.05, 87.5, 6.74, 47.23),
    3: (15.01, 4.05, 87.5, 2.09, 56.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -1.79213e-05, -2.20392e-08, 4.39447e-12, -4.83129e-13),
}  # fmt: skip


def rows(d9, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.0, 2.6, (1.804, 46.6)),  # 1
        (18.1, 15.41, None),
        (38.618, 1.8, (1.804, 46.6)),
        (14.968, 5.55, None),
        (-38.773, 1.36, (1.497, 81.5)),  # 5
        (13.721, 7.0, (1.8061, 33.3)),
        (-41.538, 1.68, None),
        (-21.935, 1.32, (1.883, 40.8)),
        (1151.046, d9, None),
        (0.0, 0.3, None),  # 10
        (20.995, 2.0, (1.6727, 32.1)),
        (-147.709, 1.0, None),
        (0.0, 2.0, None),  # 13: stop
        (-32.712, 0.93, (1.883, 40.8)),
        (12.947, 3.12, (1.5927, 35.3)),  # 15
        (-71.723, 0.28, None),
        (31.397, 4.6, (1.48749, 70.2)),
        (-10.807, 1.18, (1.8061, 33.3)),
        (-120.666, 0.22, None),
        (103.273, 5.01, (1.497, 81.5)),  # 20
        (-14.923, 0.33, None),
        (86.516, 2.46, (1.58313, 59.4)),
        (-49.317, d23, None),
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
