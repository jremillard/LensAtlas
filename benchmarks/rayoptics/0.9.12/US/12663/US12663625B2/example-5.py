"""US12663625B2/example-5: zoom lens, 19 elements, 24.72 to 72.71 mm, f/2.88 to 2.91. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d28, d30, d33
    1: (24.72, 2.88, 38.63, 0.8, 23.13, 1.33, 16.46, 13.38),
    2: (54.0, 2.89, 21.83, 19.98, 4.61, 3.15, 12.35, 30.66),
    3: (72.71, 2.91, 16.57, 32.04, 2.56, 1.28, 13.77, 36.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -5.8929e-06, 7.20737e-10, -3.2703e-11, -1.4723e-15, 2.60321e-17),
    20: (0.0, 3.85594e-06, 1.8055e-08, -2.20012e-11, -2.64873e-13, 7.24324e-16),
    27: (0.0, -3.06143e-05, 9.85581e-09, 3.30039e-10, -6.90894e-13, -9.71715e-16),
    28: (0.0, -6.70785e-06, 3.40841e-08, 1.61547e-10, 4.28046e-13, -3.68131e-15),
}  # fmt: skip


def rows(d5, d13, d28, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (244.959, 2.1, (1.85478, 24.8)),  # 1
        (109.187, 5.9, (1.72916, 54.7)),
        (859.737, 0.15, None),
        (66.22, 7.47, (1.59522, 67.7)),
        (369.275, d5, None),  # 5
        (89.15, 1.3, (1.883, 40.8)),
        (19.271, 8.49, None),
        (-133.903, 1.1, (1.59522, 67.7)),
        (38.612, 3.96, (1.85478, 24.8)),
        (-222.314, 3.32, None),  # 10
        (-41.614, 5.26, (1.65412, 39.7)),
        (-15.847, 1.05, (1.76385, 48.5)),
        (-84.865, d13, None),
        (0.0, 0.4, None),  # 14: stop
        (35.646, 3.2, (2.001, 29.1)),  # 15
        (105.214, 2.33, None),
        (38.313, 1.1, (1.883, 40.8)),
        (20.483, 7.35, (1.59522, 67.7)),
        (-114.739, 3.2, None),
        (-33.078, 1.05, (1.77047, 29.7)),  # 20
        (35.275, 3.89, (1.497, 81.5)),
        (-458.384, 1.76, None),
        (28.726, 6.88, (1.59522, 67.7)),
        (-89.764, 0.35, None),
        (35.115, 5.0, (1.59522, 67.7)),  # 25
        (-79.121, 0.15, None),
        (-4026.92, 1.7, (1.854, 40.4)),
        (118.939, d28, None),
        (61.496, 0.9, (1.804, 46.5)),
        (25.279, d30, None),  # 30
        (-88.401, 1.4, (1.6134, 44.3)),
        (32.848, 7.96, (2.0033, 28.3)),
        (198.042, d33, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
