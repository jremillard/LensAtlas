"""US10502937B2/example-17: zoom lens, 13 elements, 4.25 to 62.45 mm, f/1.7 to 2.9. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19, d29
    1: (4.25, 1.7, 41.49, 0.6, 43.88, 13.84, 1.7, 7.06, 0.007381),
    2: (16.29, 2.25, None, 28.03, 16.45, 7.79, 5.25, 9.56, 0.00611),
    3: (62.45, 2.9, None, 43.33, 1.15, 1.37, 15.09, 6.14, -0.001523),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.59538e-05, 1.24894e-06, -4.30344e-08, 5.20431e-10, -2.97226e-12),
    9: (0.0, -5.09126e-05, 3.60788e-07, -1.1527e-08, 5.81889e-11, 0.0),
    13: (0.0, -1.98329e-05, 2.65626e-08, 0.0, 0.0, 0.0),
    14: (0.0, 4.2936e-05, 3.62189e-08, 0.0, 0.0, 0.0),
    18: (0.0, 3.66944e-05, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, 3.18078e-05, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 7.66172e-05, -3.23939e-07, 0.0, 0.0, 0.0),
    21: (0.0, 2.75164e-04, -1.0954e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.583, 1.6, (2.001, 29.13)),  # 1
        (42.537, 9.27, (1.5725, 57.74)),
        (2639.872, 0.25, None),
        (47.965, 6.42, (1.7725, 49.6)),
        (574.373, d5, None),  # 5
        (134.598, 1.0, (1.7725, 49.6)),
        (9.8, 8.29, None),
        (-19.261, 1.0, (1.75501, 51.16)),
        (23.427, 0.5, None),
        (39.761, 4.0, (2.001, 29.13)),  # 10
        (-38.266, d11, None),
        (0.0, d12, None),  # 12: stop
        (15.262, 5.68, (1.7645, 49.09)),
        (-124.392, 1.59, None),
        (28.88, 1.0, (1.85025, 30.05)),  # 15
        (9.83, 4.4, (1.43875, 94.66)),
        (-26.249, d17, None),
        (1170.605, 1.0, (1.53071, 55.69)),
        (13.196, d19, None),
        (22.608, 4.15, (1.53071, 55.69)),  # 20
        (-44.164, 0.48, None),
        (-33.947, 1.0, (1.78472, 25.68)),
        (8.0, 5.1, (1.8919, 37.13)),
        (-22.991, 1.41, None),
        (0.0, 1.66, (1.51633, 64.14)),  # 25
        (0.0, 1.1, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, d29, None),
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
