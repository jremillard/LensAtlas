"""US8199412B2/example-4: zoom lens, 11 elements, 5.16 to 24.3 mm, f/4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d21, d23
    1: (5.16, 4.0, 37.515, 1.07, 6.37, 8.08, 2.3, 2.9),
    2: (6.94, 4.7, None, 2.14, 5.3, 6.66, 4.26, 2.36),
    3: (10.71, 5.48, None, 4.19, 3.25, 5.15, 5.16, 2.97),
    4: (17.03, 4.76, None, 5.86, 1.56, 3.08, 7.26, 2.94),
    5: (24.3, 6.0, None, 6.74, 0.74, 0.74, 8.91, 3.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.48617e-05, -5.42504e-07, -3.18389e-08, -2.99503e-11),
    6: (0.103, 1.88581e-04, -1.3491e-06, -2.36497e-09, -1.94675e-10),
    8: (0.0, -2.35584e-04, -1.32204e-05, 3.15896e-06, -2.25399e-07),
    9: (0.0, -5.1306e-04, 4.01716e-06, 2.45377e-06, -3.34588e-07),
    14: (0.0, -5.82384e-04, 1.18291e-05, -2.42737e-07, 2.48438e-09),
    15: (0.0, 2.34088e-04, 1.27093e-05, -1.78669e-08, 0.0),
    22: (0.0, -3.26238e-04, -2.47744e-05, 1.11619e-06, 6.14421e-08),
    23: (0.0, -4.45339e-04, -3.24082e-05, 9.78994e-07, 8.53031e-08),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.098, 0.7, (2.00069, 25.46)),  # 1
        (11.134, 2.62, None),
        (0.0, 8.15, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (15.428, 2.75, (1.6935, 53.21)),  # 5
        (-12.285, -0.5, None),
        (0.0, d7, None),
        (-16.262, 0.7, (1.8061, 40.92)),
        (51.613, 0.61, None),
        (-13.276, 1.72, (1.92286, 20.88)),  # 10
        (-6.477, 0.48, (1.816, 46.62)),
        (45.774, d12, None),
        (0.0, d13, None),  # 13: stop
        (6.941, 3.29, (1.497, 81.54)),
        (-11.82, 0.2, None),  # 15
        (10.707, 2.95, (1.497, 81.54)),
        (-30.181, 0.5, (1.72916, 54.68)),
        (24.007, 0.59, None),
        (8.282, 0.5, (2.00069, 25.46)),
        (3.684, 1.96, (1.58913, 61.14)),  # 20
        (4.711, d21, None),
        (22.945, 1.37, (1.53071, 55.6)),
        (-50.722, d23, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
