"""US8018659B2/example-17: zoom lens, 12 elements, 6.047 to 29.959 mm, f/3.93 to 4.82. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17, d20
    1: (6.04738, 3.9288, 36.8, 0.60051, 9.46571, 5.22371, 4.17404),
    2: (13.53474, 4.241, 16.0, 5.3934, 4.67549, 3.31714, 6.08801),
    3: (29.95923, 4.8167, 7.2, 8.6799, 1.38634, 1.36251, 8.03548),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0342, -5.1096e-05, 3.9696e-08, -1.1548e-08),
    6: (0.2138, -8.0734e-05, -1.9246e-06, 0.0),
    7: (0.0411, 2.5206e-05, -3.6405e-07, 0.0),
    16: (0.1251, -2.2276e-04, -4.1935e-06, 1.3656e-07),
    18: (-0.0925, -3.2272e-04, 4.4236e-06, -2.4013e-07),
    23: (-0.1594, 8.6051e-06, -5.3997e-06, 2.9886e-08),
}  # fmt: skip


def rows(d7, d14, d17, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.555, 1.0, (2.00069, 25.46)),  # 1
        (14.3812, 1.9, None),
        (0.0, 9.5, (2.14352, 17.77)),
        (0.0, 0.2, None),
        (13.384, 0.1, (1.63494, 23.22)),  # 5
        (9.5949, 2.8, (1.7432, 49.34)),
        (-33.9738, d7, None),
        (-110.3976, 0.5, (1.804, 46.57)),
        (13.9738, 0.4, None),
        (-42.2586, 0.5, (1.788, 47.37)),  # 10
        (21.6286, 0.4, None),
        (-14.6928, 0.5, (1.7725, 49.6)),
        (4.6945, 1.0, (1.8081, 22.76)),
        (16.5493, d14, None),
        (0.0, 0.8, None),  # 15: stop
        (11.7378, 1.5, (1.51633, 64.14)),
        (-40.268, d17, None),
        (14.724, 2.2, (1.7432, 49.34)),
        (-6.4219, 0.5, (1.8081, 22.76)),
        (-12.4275, d20, None),  # 20
        (-86.9726, 0.6, (2.095, 29.4)),
        (8.153, 6.9787, None),
        (7.8706, 3.0, (1.5254, 56.25)),
        (-31.6596, 2.56393, None),
        (0.0, 0.8, (1.51633, 64.14)),  # 25
        (0.0, 0.7994, None),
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
