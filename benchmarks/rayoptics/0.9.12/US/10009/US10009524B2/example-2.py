"""US10009524B2/example-2: zoom lens, 14 elements, 11.449 to 33.526 mm, f/1.87 to 2.91. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d4, d8, d15, d21, d23, d25
    1: (11.4494, 1.87204, 41.5279, 0.5, 15.9574, 0.8715, 10.3, 4.0149, 13.5911, 1.306005),
    2: (19.5986, 2.33535, None, 5.2775, 8.3408, 1.8469, 5.4204, 16.777, 12.8744, 1.304673),
    3: (33.5264, 2.91208, None, 12.0455, 4.0, 1.6518, 0.8, 30.0825, 12.5542, 1.30916),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.34852e-05, -1.96636e-07, 1.26189e-09, -4.7991e-12, 6.98368e-15),
    4: (0.0, -5.56107e-06, -3.00787e-07, 1.78115e-09, -9.38296e-12, 0.0),
    9: (0.0, -1.4356e-04, -7.8068e-07, 2.81134e-08, -3.91234e-10, 0.0),
    10: (0.0, 6.8157e-06, 4.98074e-07, 1.88771e-08, -3.13905e-10, 0.0),
    12: (0.0, 1.66392e-04, 9.58578e-07, -2.25833e-09, -8.77538e-11, 0.0),
    18: (0.0, -4.8738e-05, -3.84157e-08, -1.27037e-09, 4.71921e-12, 0.0),
    22: (0.0, -4.12307e-06, -5.41018e-08, 2.56419e-10, 5.40421e-13, 0.0),
    23: (0.0, 1.59102e-05, -1.6006e-07, 1.209e-09, -1.79066e-12, 0.0),
}  # fmt: skip


def rows(d2, d4, d8, d15, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.5171, 3.3293, (1.58113, 53.2)),  # 1
        (-131.9535, d2, None),
        (-77.4299, 1.15, (1.85, 47)),
        (18.3931, d4, None),
        (-25.9742, 0.9, (1.63834, 22.2)),  # 5
        (51.0735, 0.01, (1.56732, 42.8)),
        (51.0735, 1.8994, (1.86718, 40)),
        (-23.1603, d8, None),
        (-22.16, 0.5, (1.91182, 29.2)),
        (-55.2576, 0.3, None),  # 10
        (0.0, 1.2294, None),  # 11: stop
        (-18.3214, 0.6, (1.57358, 62.6)),
        (34.5298, 0.01, (1.56732, 42.8)),
        (34.5298, 2.4459, (1.98911, 20.6)),
        (-32.621, d15, None),  # 15
        (18.4055, 4.6312, (1.497, 81.6)),
        (-31.739, 0.15, None),
        (46.487, 3.2157, (1.84355, 47.2)),
        (-20.2602, 0.01, (1.56732, 42.8)),
        (-20.2602, 0.7, (1.64912, 23.7)),  # 20
        (15.1992, d21, None),
        (19.1075, 5.577, (1.51845, 70)),
        (177.488, d23, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
