"""US8711489B2/example-1-3: zoom lens, 10 elements, 12.242 to 48.955 mm, f/3.57 to 6.43. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d15, d17
    1: (12.242, 3.57, 44.89, 5.5737, 31.0492, 2.0, 10.2852),
    2: (24.488, 4.79, None, 6.8731, 13.9977, 4.8188, 23.2185),
    3: (48.955, 6.43, None, 5.6229, 1.5, 17.3305, 24.4548),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 3.337e-06, 2.0165e-08, -1.0212e-09, 5.4041e-12, -8.9913e-15),
    4: (-1.4987, 1.9557e-05, 2.3806e-08, -2.9483e-09, 1.8044e-11, -3.8073e-14),
    9: (-0.3907, -6.9351e-06, -5.4996e-08, 1.7195e-09, 0.0, 0.0),
    10: (-1.7574, 4.1334e-05, -1.3416e-07, 1.899e-09, 0.0, 0.0),
    16: (202.728, 1.7522e-04, -1.6346e-05, 9.6613e-07, -2.8814e-08, 3.2583e-10),
    17: (3.6836, 1.5822e-04, -1.705e-05, 9.1924e-07, -2.5812e-08, 2.7439e-10),
}  # fmt: skip


def rows(d6, d8, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.278, 1.5, (1.7725, 49.6)),  # 1
        (15.8293, 6.79, None),
        (57.6, 1.5, (1.58313, 59.38)),
        (14.2261, 5.19, None),
        (26.3919, 4.36, (1.84666, 23.78)),  # 5
        (7000.0, d6, None),
        (-31.1517, 0.8, (1.804, 46.57)),
        (-2000.0, d8, None),
        (15.5216, 3.77, (1.6935, 53.21)),
        (-50.1195, 1.5, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (39.2759, 2.67, (1.48749, 70.23)),
        (270.4115, 0.8, (1.90366, 31.32)),
        (10.0543, 3.86, (1.48749, 70.23)),
        (-21.2114, d15, None),  # 15
        (-492.9354, 1.0, (1.6935, 53.21)),
        (20.7531, d17, None),
        (-86.4143, 3.7, (1.92286, 18.9)),
        (-32.09, 10.7674, None),
        (0.0, 4.08, (1.51633, 64.14)),  # 20
        (0.0, 0.745, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
