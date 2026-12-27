"""US11899190B2/example-1: zoom lens, 11 elements, 20.805 to 57.632 mm, f/3.56 to 5.82. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d17, d19
    1: (20.8055, 3.55615, 46.5161, 0.5, 19.8796, 3.3822, 11.9161),
    2: (34.6275, 4.51096, None, 8.1168, 8.5912, 5.5637, 21.6852),
    3: (57.6324, 5.81812, None, 22.5853, 2.4765, 6.856, 36.6921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (0.0, -4.06579e-07, -1.51085e-07, -1.30108e-10, 9.76551e-13, -2.89506e-13, 0.0),
    12: (0.0, 3.76357e-05, -2.51451e-07, 2.94985e-09, -5.5388e-11, 0.0, 0.0),
    18: (0.0, 2.76685e-04, -4.52645e-06, 5.61616e-08, -3.12569e-10, 4.54348e-13, -3.13535e-15),
    19: (0.0, 2.76186e-04, -3.93458e-06, 2.41588e-08, 5.03343e-10, -1.15334e-11, 6.90534e-14),
}  # fmt: skip


def rows(d2, d9, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (74.8474, 4.2394, (1.58913, 61.3)),  # 1
        (452.2494, d2, None),
        (52.1142, 1.1, (2.001, 29.1)),
        (14.9198, 9.2831, None),
        (-54.187, 3.575, (1.59283, 68.6)),  # 5
        (17.8952, 8.74, (1.85883, 30)),
        (-40.0279, 0.5866, None),
        (-30.763, 0.8, (1.834, 37.3)),
        (712.1901, d9, None),
        (0.0, 1.4, None),  # 10: stop
        (18.5534, 3.54, (1.80998, 40.9)),
        (66.9979, 0.801, None),
        (35.5905, 3.1266, (1.497, 81.6)),
        (-35.5905, 1.8733, None),
        (0.0, 0.6, (1.8061, 33.3)),  # 15
        (10.2222, 4.7846, (1.497, 81.6)),
        (-24.6199, d17, None),
        (-27.5564, 1.1833, (1.58313, 59.5)),
        (191.0158, d19, None),
        (-47.0454, 2.6843, (1.92286, 20.9)),  # 20
        (-34.6132, 21.4551, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
