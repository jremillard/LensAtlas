"""US11899190B2/example-4: zoom lens, 11 elements, 20.804 to 57.627 mm, f/3.5 to 5.66. RayOptics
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
    1: (20.8042, 3.50109, 46.4451, 0.5, 20.1234, 3.0881, 10.9833),
    2: (34.6249, 4.41409, None, 8.6233, 8.4778, 5.134, 20.7048),
    3: (57.6268, 5.65525, None, 24.1729, 2.4597, 5.891, 36.2704),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (0.0, 1.1877e-05, -1.36194e-07, 3.5336e-09, -4.08877e-12, -1.76149e-13, 0.0),
    12: (0.0, 4.53798e-05, -2.77454e-07, 8.46457e-09, -5.88179e-11, 0.0, 0.0),
    18: (0.0, 2.45719e-04, -4.54997e-06, 8.76814e-08, -1.13094e-09, 7.6102e-12, -1.04239e-14),
    19: (0.0, 2.44105e-04, -3.68164e-06, 4.71067e-08, -2.84536e-10, -1.57769e-12, 2.4858e-14),
}  # fmt: skip


def rows(d2, d9, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.8276, 4.2468, (1.58913, 61.3)),  # 1
        (331.7301, d2, None),
        (53.606, 1.1, (2.001, 29.1)),
        (14.9011, 9.2528, None),
        (-63.5428, 3.575, (1.59283, 68.6)),  # 5
        (17.8668, 8.74, (1.85883, 30)),
        (-46.6985, 0.4616, None),
        (-37.1741, 0.8, (1.834, 37.3)),
        (311.0603, d9, None),
        (0.0, 1.4, None),  # 10: stop
        (18.5638, 3.54, (1.80998, 40.9)),
        (90.8299, 1.8565, None),
        (41.5567, 3.2327, (1.497, 81.6)),
        (-41.5567, 1.2184, None),
        (-1357.3592, 0.6, (1.85, 32.4)),  # 15
        (9.8107, 4.876, (1.59283, 68.6)),
        (-33.1712, d17, None),
        (-27.4357, 1.4948, (1.58313, 59.5)),
        (191.0158, d19, None),
        (-47.867, 2.7387, (1.92286, 20.9)),  # 20
        (-34.3471, 22.0525, None),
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
