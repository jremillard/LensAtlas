"""US10215972B2/data-3: zoom lens, 16 elements, 24.76 to 67.98 mm, f/2.92 to 2.91. RayOptics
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
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d13, d20, d25, d28
    1: (24.76, 2.92, 41.15, 56.4, 2.85, 24.49, 1.2, 4.8),
    2: (30.1, 2.92, 35.71, 38.56, 4.85, 23.52, 3.55, 3.42),
    3: (67.98, 2.91, 17.65, 4.37, 21.92, 1.78, 8.19, 20.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 9.82513e-07, 7.25887e-10, -1.78147e-12, 1.5876e-15, -5.28187e-19),
    15: (0.0, 8.47133e-07, 2.5139e-09, -1.93121e-11, 3.46857e-14, 0.0),
    30: (0.0, 1.30471e-07, -4.75408e-09, 1.65473e-11, -3.38681e-14, 3.09924e-17),
}  # fmt: skip


def rows(d6, d13, d20, d25, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (165.083, 2.5, (1.76385, 48.5)),  # 1
        (36.605, 11.05, None),
        (-384.87, 2.3, (1.7725, 49.6)),
        (50.205, 0.15, None),
        (49.911, 4.73, (1.85478, 24.8)),  # 5
        (114.28, d6, None),
        (-289.456, 1.9, (1.80518, 25.4)),
        (113.45, 4.83, (1.7725, 49.6)),
        (-110.509, 0.15, None),
        (71.47, 5.79, (1.62299, 58.2)),  # 10
        (-104.366, 0.15, None),
        (40.408, 4.08, (1.6968, 55.5)),
        (117.279, d13, None),
        (0.0, 2.2, None),
        (-85.144, 1.3, (1.883, 40.8)),  # 15
        (56.965, 2.08, None),
        (-85.145, 1.3, (1.83481, 42.7)),
        (81.183, 3.56, (1.80518, 25.4)),
        (-55.401, 0.7, None),
        (0.0, d20, None),  # 20: stop
        (1217.305, 1.3, (1.84666, 23.9)),
        (30.036, 5.67, (1.497, 81.5)),
        (-48.71, 0.15, None),
        (38.193, 4.64, (1.76385, 48.5)),
        (-197.504, d25, None),  # 25
        (-217.481, 3.12, (1.95906, 17.5)),
        (-46.129, 1.34, (1.738, 32.3)),
        (31.367, d28, None),
        (88.514, 5.73, (1.58313, 59.4)),
        (-81.954, 38.37, None),  # 30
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
