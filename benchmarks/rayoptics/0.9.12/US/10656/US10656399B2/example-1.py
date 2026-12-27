"""US10656399B2/example-1: zoom lens, 18 elements, 4.85 to 173.88 mm, f/1.67 to 3.93. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d17, d25, d28
    1: (4.85, 1.67, 32.695, 0.6, 47.36, 19.09, 6.28),
    2: (28.45, 2.85, None, 32.65, 15.31, 7.67, 17.7),
    3: (173.88, 3.93, None, 46.79, 1.17, 17.59, 7.77),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 5.49956e-05, -3.4766e-07, 5.13183e-10),
    19: (0.0, -2.2445e-05, 1.50738e-07, 0.0),
    20: (0.0, 4.37691e-05, 2.1357e-07, 0.0),
    26: (0.0, -2.90968e-05, 0.0, 0.0),
    29: (0.0, -3.96199e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d17, d25, d28):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (332.115, 1.46, (1.788, 47.37)),  # 1
        (71.806, 11.06, (1.43875, 94.93)),
        (-226.752, 0.2, None),
        (93.546, 6.39, (1.43875, 94.93)),
        (-15000.0, 0.1, None),  # 5
        (68.619, 1.0, (1.6935, 53.21)),
        (45.383, 7.25, (1.43875, 94.93)),
        (199.249, 0.1, None),
        (39.454, 5.81, (1.43875, 94.93)),
        (198.187, d10, None),  # 10
        (169.894, 1.1, (1.7645, 49.09)),
        (7.316, 4.5, None),
        (-13.223, 0.5, (1.7725, 49.6)),
        (819.769, 0.54, None),
        (26.168, 3.0, (1.84666, 23.78)),  # 15
        (-29.385, 0.5, (1.72916, 54.68)),
        (523.792, d17, None),
        (0.0, 1.2, None),  # 18: stop
        (18.843, 5.0, (1.497, 81.54)),
        (-72.173, 0.66, None),  # 20
        (195.234, 0.7, (1.90043, 37.37)),
        (70.0, 3.7, (1.497, 81.61)),
        (-24.09, 0.2, None),
        (97.562, 0.6, (1.7725, 49.6)),
        (22.0, d25, None),  # 25
        (19.24, 5.3, (1.43875, 94.93)),
        (-17.69, 0.6, (1.84666, 23.78)),
        (-22.901, d28, None),
        (50.73, 0.7, (1.883, 40.76)),
        (8.671, 3.39, (1.53172, 48.84)),  # 30
        (-19.941, 5.21, None),
        (0.0, 2.1, (1.51633, 64.14)),
        (0.0, 1.6, None),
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
