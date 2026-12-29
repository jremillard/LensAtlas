"""US9939621B2/table-15: zoom lens, 9 elements, 10.2 to 29.4 mm, f/3.6 to 6.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (10.2, 3.6, 38.8, 17.84, 1.61, 6.5, 12.589244),
    2: (19.99, None, None, 5.24, 7.63, 9.11, 12.575102),
    3: (29.4, 6.35, 15.6, 1.15, 12.53, 12.31, 12.588219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.642e-04, -1.853e-07, -1.249e-08, -2.299e-10),
    7: (0.0, -1.148e-04, 9.544e-07, -2.877e-08, -5.249e-10),
    16: (0.0, -2.139e-05, 1.247e-06, -5.518e-08, 0.0),
    18: (0.0, 4.282e-05, -1.969e-06, 1.391e-08, -3.253e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.074, 1.0, (1.7678, 49.7)),  # 1
        (10.582, 2.22, None),
        (21.472, 1.0, (1.7766, 48.7)),
        (9.015, 0.6, None),
        (11.386, 2.67, (2.0006, 25.5)),  # 5
        (22.956, d6, None),
        (15.422, 1.2, (1.4978, 82.6)),
        (-460.71, 1.48, None),
        (9.744, 0.6, (1.8081, 22.7)),
        (6.869, 1.2, (1.883, 40.8)),  # 10
        (7.816, 2.11, None),
        (0.0, 1.5, None),  # 12: stop
        (14.686, 1.63, (1.4978, 82.6)),
        (-19.11, d14, None),
        (10.782, 0.8, (1.6908, 36.5)),  # 15
        (7.017, d16, None),
        (0.0, 2.5, (1.7007, 56.3)),
        (-28.026, d18, None),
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
    lens = build(table, focal / (f_number or 4), angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
