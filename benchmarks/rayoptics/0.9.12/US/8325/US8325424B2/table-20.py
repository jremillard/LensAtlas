"""US8325424B2/table-20: zoom lens, 8 elements, 5.146 to 29.106 mm, f/3.3 to 5.64. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1459, 3.30007, 39.6542, 0.5, 13.6634, 2.0228, 5.806, 0.514267),
    2: (12.2513, 4.13787, None, 6.8693, 4.901, 5.904, 6.4698, 0.489607),
    3: (29.1062, 5.6373, None, 13.9472, 1.45, 14.0872, 2.5563, 0.492005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.25518e-06, 8.05537e-08, -1.83404e-09, 1.3619e-11),
    4: (0.0, 3.7637e-04, -5.5449e-06, 4.02068e-08, -8.60389e-11),
    5: (-3.69163, 2.59884e-03, -5.44387e-05, 1.45475e-06, -2.17379e-08),
    9: (-0.414883, -9.21666e-05, -2.91362e-07, 1.6043e-06, 2.49143e-07),
    14: (0.0, -1.24204e-04, 2.14219e-05, -1.13415e-06, 2.25228e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.71329, 0.7, (2.0017, 20.6)),  # 1
        (19.42508, 2.8, (1.76802, 49.2)),
        (-115.2036, d3, None),
        (-21.87243, 0.9, (1.85976, 40.6)),
        (5.39818, 0.9244, None),  # 5
        (7.35762, 1.7, (1.94595, 18)),
        (16.90012, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.5509, 2.0, (1.85976, 40.6)),
        (32.15726, 0.75, (1.92286, 20.9)),  # 10
        (4.10556, 0.65, None),
        (28.55014, 1.7, (1.883, 40.8)),
        (-13.03525, d13, None),
        (-56.93994, 1.75, (1.77377, 47.2)),
        (-11.83795, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
