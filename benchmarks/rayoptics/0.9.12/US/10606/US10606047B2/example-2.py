"""US10606047B2/example-2: zoom lens, 18 elements, 16.4 to 34 mm, f/2.86 to 2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d24, d32
    1: (16.4, 2.86, 53.8, 28.281, 3.0, 14.025, 25.145),
    2: (23.5, 2.79, None, 12.865, 12.629, 7.93, 31.652),
    3: (34.0, 2.81, None, 2.0, 18.705, 1.2, 45.295),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.26673e-06, -8.06378e-10, -5.17432e-12, 6.92202e-15),
    2: (-1.0, 7.3997e-06, -1.69408e-09, 8.62137e-11, -2.7605e-13),
    3: (0.0, -3.24223e-06, -1.8295e-09, 4.19496e-11, -1.68279e-13),
    24: (0.0, -1.72282e-06, -2.38905e-09, 2.61824e-11, -6.18766e-14),
    32: (0.0, 1.58498e-05, 1.18507e-08, -1.55976e-11, 3.21472e-14),
}  # fmt: skip


def rows(d8, d16, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (150.10753, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 11.635, None),
        (-200.0, 1.7, (1.7669, 46.9)),
        (110.26615, 3.043, None),
        (-91.18897, 1.7, (1.497, 81.7)),  # 5
        (92.62695, 1.2, None),
        (59.51795, 4.893, (1.7552, 27.6)),
        (-144.55653, d8, None),
        (54.17771, 3.853, (1.57957, 53.7)),
        (-168.15683, 0.1, None),  # 10
        (48.15476, 1.4, (1.84666, 23.8)),
        (20.82567, 4.835, (1.60342, 38)),
        (71.9801, 5.918, None),
        (58.01895, 5.14, (1.5168, 63.9)),
        (-52.48261, 1.4, (1.84666, 23.8)),  # 15
        (-74.41904, d16, None),
        (0.0, 3.263, None),  # 17: stop
        (-43.11863, 1.3, (1.90265, 35.7)),
        (-3362.0037, 0.1, None),
        (104.17981, 3.392, (1.84666, 23.8)),  # 20
        (-70.96939, 2.0, None),
        (-123.26792, 1.3, (1.804, 46.6)),
        (39.25731, 2.9, (1.80518, 25.4)),
        (97.15002, d24, None),
        (33.1469, 7.392, (1.497, 81.7)),  # 25
        (-45.99196, 0.1, None),
        (42.33821, 8.071, (1.497, 81.7)),
        (-28.0, 1.5, (1.801, 34.9)),
        (51.31589, 0.526, None),
        (39.34858, 5.507, (1.497, 81.7)),  # 30
        (-147.88723, 2.0, (1.8061, 41)),
        (527.01174, d32, None),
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
