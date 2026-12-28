"""US10261292B2/example-4: zoom lens, 19 elements, 71.8 to 171 mm, f/4.49 to 5.81. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d13, d18, d33
    1: (71.8, 4.49, 16.75, 3.0, 51.61, 45.980248),
    2: (105.0, 4.49, None, 16.35, 29.73, 54.520463),
    3: (171.0, 5.81, 7.05, 29.63, 2.26, 68.747533),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.69021e-06, 5.54096e-12, 7.83798e-13, -6.49343e-16),
    6: (-1.0, -1.58234e-08, -6.5432e-10, 1.68055e-12, -1.66708e-15),
    9: (-1.0, -4.30423e-07, 3.77549e-10, -9.17482e-13, 8.05198e-16),
}  # fmt: skip


def rows(d13, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.29, 2.53, (1.58913, 61.22)),  # 1
        (36.5, 0.2, (1.56093, 36.64)),
        (32.34, 13.84, None),
        (49.85, 6.0, (1.78472, 25.64)),
        (160.84, 5.95, None),  # 5
        (-102.97, 0.2, (1.56093, 36.64)),
        (-101.81, 1.8, (1.801, 34.92)),
        (181.76, 2.1, None),
        (63.72, 7.0, (1.62299, 58.12)),
        (-118.25, 0.1, None),  # 10
        (110.6, 1.84, (1.79504, 28.69)),
        (34.5, 7.5, (1.56883, 56)),
        (-1145.44, d13, None),
        (-214.52, 1.45, (1.6968, 55.52)),
        (48.73, 4.5, (1.80809, 22.74)),  # 15
        (128.2, 1.8, None),
        (-105.54, 1.45, (1.59319, 67.9)),
        (127.16, d18, None),
        (0.0, 1.5, None),  # 19: stop
        (53.73, 4.0, (1.49782, 82.57)),  # 20
        (-87.39, 0.1, None),
        (46.05, 5.0, (1.49782, 82.57)),
        (-67.33, 1.41, (1.902, 25.26)),
        (218.68, 16.82, None),
        (63.38, 4.5, (1.902, 25.26)),  # 25
        (-46.65, 1.5, (1.741, 52.76)),
        (106.75, 5.03, None),
        (-215.29, 1.5, (2.00069, 25.46)),
        (42.88, 4.93, None),
        (74.24, 4.5, (1.85026, 32.35)),  # 30
        (-76.5, 9.75, None),
        (-28.93, 1.41, (1.79504, 28.69)),
        (-56.04, d33, None),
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
