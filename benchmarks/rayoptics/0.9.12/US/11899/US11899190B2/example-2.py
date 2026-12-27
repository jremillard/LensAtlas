"""US11899190B2/example-2: zoom lens, 11 elements, 20.805 to 57.63 mm, f/3.57 to 5.81. RayOptics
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
    1: (20.8053, 3.57083, 46.692, 0.5, 19.7087, 2.9215, 12.294),
    2: (34.6272, 4.51102, None, 8.7066, 8.3001, 5.9516, 20.9631),
    3: (57.6301, 5.80599, None, 25.4486, 2.5274, 7.2409, 36.2231),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (0.0, 2.37925e-06, -2.0887e-07, 1.86643e-09, -1.36154e-11, -1.95074e-13, 0.0),
    12: (0.0, 3.88512e-05, -2.93102e-07, 4.60572e-09, -5.77765e-11, 0.0, 0.0),
    18: (0.0, 2.36793e-04, -3.8777e-06, 6.37251e-08, -7.56853e-10, 4.93569e-12, -8.49844e-15),
    19: (0.0, 2.39528e-04, -3.14396e-06, 2.40725e-08, 2.5966e-10, -8.75404e-12, 6.41106e-14),
}  # fmt: skip


def rows(d2, d9, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (79.0512, 3.9852, (1.58913, 61.3)),  # 1
        (433.2915, d2, None),
        (52.4162, 1.1, (1.90366, 31.3)),
        (14.3826, 9.6762, None),
        (-53.5391, 3.575, (1.59283, 68.6)),  # 5
        (17.398, 8.74, (1.85883, 30)),
        (-37.416, 0.4308, None),
        (-31.6882, 0.8, (1.85, 32.4)),
        (204.4024, d9, None),
        (0.0, 1.4, None),  # 10: stop
        (18.3208, 3.54, (1.80998, 40.9)),
        (67.3256, 0.6734, None),
        (36.3845, 3.315, (1.497, 81.6)),
        (-36.3845, 1.8357, None),
        (0.0, 0.6, (1.8061, 33.3)),  # 15
        (10.2444, 4.5235, (1.497, 81.6)),
        (-28.728, d17, None),
        (-33.6248, 1.1869, (1.58313, 59.5)),
        (191.0158, d19, None),
        (-44.4984, 2.8302, (1.92286, 20.9)),  # 20
        (-32.7872, 22.1972, None),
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
