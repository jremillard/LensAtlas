"""US8611019B2/embodiment-3: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4901, 3.64064, 40.6327, 15.9226, 3.2285, 5.8973, 14.19931),
    2: (24.234, 5.30504, None, 6.4243, 7.462, 7.3296, 14.199242),
    3: (40.5304, 5.82484, None, 0.6, 14.3877, 8.8907, 14.199068),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0, 7.0847e-07, 0.0, 0.0),
    2: (0.0, -2.48204e-05, 1.06655e-07, 1.00477e-08, 5.5607e-11),
    3: (0.0, -1.76159e-05, 3.45796e-07, 2.23873e-08, -2.37117e-10),
    4: (0.0, 0.0, 1.20476e-06, 0.0, 0.0),
    7: (0.0, -3.50363e-05, -5.66078e-07, 2.33699e-08, -2.28748e-09),
    8: (0.0, 5.69539e-05, -8.34725e-07, 1.73616e-08, -2.32162e-09),
    15: (0.0, -2.83984e-04, 1.62802e-07, -1.03191e-08, 7.16312e-10),
    16: (0.0, -2.72867e-04, -2.84701e-06, 0.0, 0.0),
    17: (0.0, 4.75592e-05, -1.19058e-07, 0.0, 0.0),
    18: (0.0, -9.33812e-06, 4.8566e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.0492, 0.8, (1.854, 40.4)),  # 1
        (9.2353, 5.4538, None),
        (-16.403, 0.6, (1.587, 59.6)),
        (80.201, 0.2, None),
        (18.4228, 1.1756, (2.00272, 19.3)),  # 5
        (28.2608, d6, None),
        (11.6316, 1.8732, (1.7555, 45.6)),
        (106.4204, 1.1146, None),
        (0.0, 2.0, None),  # 9: stop
        (20.6144, 0.4, (1.90366, 31.3)),  # 10
        (7.4922, 2.9248, (1.497, 81.6)),
        (-28.6148, 0.5, None),
        (29.5506, 1.3, (1.56732, 42.8)),
        (-124.1931, d14, None),
        (37.9797, 0.4, (1.81, 41)),  # 15
        (9.0285, d16, None),
        (64.3057, 3.5793, (1.7555, 45.6)),
        (-35.9647, d18, None),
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
