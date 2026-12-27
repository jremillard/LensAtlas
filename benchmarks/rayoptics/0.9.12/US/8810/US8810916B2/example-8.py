"""US8810916B2/example-8: zoom lens, 13 elements, 8.75 to 84.01 mm, f/4.05 to 8.11. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d18, d21
    1: (8.75, 4.05, 34.005, 0.4, 8.11, 11.62, 2.04, 1.7),
    2: (27.12, 6.1, None, 6.15, 4.33, 4.48, 3.52, 5.38),
    3: (84.01, 8.11, None, 10.62, 0.53, 0.32, 3.34, 9.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.04802e-05, -4.61797e-08, 5.36627e-12),
    10: (1.0, -1.61099e-04, -2.44514e-06, 0.0),
    12: (0.0, -3.10412e-04, -2.85562e-07, -1.21562e-07),
    13: (0.0, 1.53258e-04, 9.16443e-06, 0.0),
    23: (0.0, -2.15618e-04, -2.61252e-06, 6.02795e-08),
}  # fmt: skip


def rows(d3, d8, d11, d18, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.594, 0.69, (1.94595, 17.98)),  # 1
        (11.54, 2.15, (1.7725, 49.6)),
        (-997.547, d3, None),
        (-101.65, 0.63, (1.90366, 31.32)),
        (8.413, 1.58, None),  # 5
        (-13.145, 0.63, (1.83481, 42.71)),
        (6.44, 1.45, (1.94595, 17.98)),
        (32.04, d8, None),
        (0.0, 0.63, None),  # 9: stop
        (15.206, 1.11, (1.497, 81.54)),  # 10
        (-27.452, d11, None),
        (5.473, 2.83, (1.497, 81.54)),
        (-33.033, 0.92, None),
        (11.128, 0.63, (1.84666, 23.78)),
        (5.638, 0.87, None),  # 15
        (9.831, 2.86, (1.74077, 27.79)),
        (-3.776, 0.63, (2.00069, 25.46)),
        (-128.268, d18, None),
        (287.254, 2.09, (1.76182, 26.52)),
        (-4.276, 0.63, (1.883, 40.76)),  # 20
        (9.853, d21, None),
        (91.052, 2.56, (1.52542, 55.78)),
        (-12.008, 0.32, None),
        (0.0, 1.12, (1.51633, 64.14)),
        (0.0, 1.18, None),  # 25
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
