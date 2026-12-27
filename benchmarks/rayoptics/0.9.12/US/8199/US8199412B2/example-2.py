"""US8199412B2/example-2: zoom lens, 11 elements, 5.13 to 24.41 mm, f/4 to 5.98. RayOptics 0.9.12.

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
    1: (5.13, 4.0, 37.66, 1.07, 7.82, 9.33, 2.41, 3.08),
    2: (6.98, 4.64, None, 2.6, 6.29, 7.76, 4.15, 2.9),
    3: (10.69, 5.42, None, 5.02, 3.88, 6.02, 5.56, 3.23),
    4: (16.97, 4.71, None, 7.09, 1.78, 3.73, 8.04, 3.05),
    5: (24.41, 5.98, None, 8.11, 0.79, 0.79, 10.38, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.22163e-05, -2.34407e-07, -4.06884e-08, -2.99503e-11),
    6: (0.14, 1.4627e-04, -6.27948e-07, -2.03499e-08, -1.52656e-10),
    8: (0.0, -1.88973e-04, -6.18139e-06, 1.82271e-06, -9.11203e-08),
    9: (0.0, -4.30157e-04, 4.38462e-06, 1.43704e-06, -1.22668e-07),
    14: (0.0, -4.86418e-04, 7.93842e-07, -4.63155e-08, -8.65107e-10),
    15: (0.0, 1.90414e-04, 2.21763e-06, 1.49314e-08, 0.0),
    22: (0.0, 8.40704e-05, 1.56758e-05, -3.92428e-06, 1.49197e-07),
    23: (0.0, 2.40464e-04, -3.02607e-06, -3.51649e-06, 1.51937e-07),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.367, 0.7, (2.00069, 25.46)),  # 1
        (10.211, 2.62, None),
        (0.0, 8.15, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (18.133, 2.75, (1.6935, 53.21)),  # 5
        (-12.328, -0.5, None),
        (0.0, d7, None),
        (-13.044, 0.7, (1.8061, 40.92)),
        (27.069, 0.61, None),
        (-25.28, 1.72, (1.92286, 20.88)),  # 10
        (-8.311, 0.48, (1.816, 46.62)),
        (45349.404, d12, None),
        (0.0, d13, None),  # 13: stop
        (7.124, 2.82, (1.497, 81.54)),
        (-12.115, 0.2, None),  # 15
        (15.022, 3.68, (1.497, 81.54)),
        (-11.056, 0.5, (1.72916, 54.68)),
        (39.806, 0.59, None),
        (9.681, 0.5, (2.00069, 25.46)),
        (4.151, 1.96, (1.58913, 61.14)),  # 20
        (5.15, d21, None),
        (13.625, 1.89, (1.53071, 55.6)),
        (-58.989, d23, None),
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
