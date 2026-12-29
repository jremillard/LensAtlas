"""US10261292B2/example-1: zoom lens, 19 elements, 71.8 to 171 mm, f/4.5 to 5.85. RayOptics 0.9.12.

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
    1: (71.8, 4.5, 16.75, 2.88, 50.68, 45.840378),
    2: (105.0, 4.97, None, 15.99, 28.98, 54.440644),
    3: (171.0, 5.85, 7.05, 29.18, 1.67, 68.585148),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.55202e-06, -5.267e-11, 6.34965e-13, -8.42324e-16),
    6: (-1.0, -2.55136e-07, -3.30788e-10, 8.73814e-13, -1.04795e-15),
    9: (-1.0, -3.88347e-07, 8.44413e-11, -3.63953e-13, 3.73708e-16),
}  # fmt: skip


def rows(d13, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.34, 2.53, (1.58913, 61.22)),  # 1
        (36.5, 0.2, (1.56093, 36.64)),
        (32.34, 14.72, None),
        (49.41, 6.0, (1.78472, 25.64)),
        (157.24, 5.73, None),  # 5
        (-102.97, 0.2, (1.56093, 36.64)),
        (-101.81, 1.8, (1.801, 34.92)),
        (180.44, 2.1, None),
        (61.54, 7.0, (1.62299, 58.12)),
        (-121.25, 0.1, None),  # 10
        (120.77, 1.84, (1.79504, 28.69)),
        (35.19, 7.5, (1.56883, 56)),
        (-704.94, d13, None),
        (-198.05, 1.45, (1.6968, 55.52)),
        (49.36, 4.5, (1.80809, 22.74)),  # 15
        (138.27, 1.8, None),
        (-109.88, 1.45, (1.59319, 67.9)),
        (114.98, d18, None),
        (0.0, 1.5, None),  # 19: stop
        (54.48, 4.0, (1.49782, 82.57)),  # 20
        (-85.93, 0.1, None),
        (44.15, 5.0, (1.49782, 82.57)),
        (-71.82, 1.41, (1.902, 25.26)),
        (189.2, 17.05, None),
        (63.27, 4.5, (1.902, 25.26)),  # 25
        (-48.56, 1.5, (1.741, 52.77)),
        (93.81, 5.05, None),
        (-250.3, 1.5, (2.00069, 25.46)),
        (42.44, 4.83, None),
        (65.08, 4.5, (1.85026, 32.35)),  # 30
        (-84.56, 9.69, None),
        (-28.63, 1.41, (1.79504, 28.69)),
        (-55.17, d33, None),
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
