"""US8878982B2/example-1: zoom lens, 15 elements, 6.26 to 61.27 mm, f/1.44 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d25, d28, d30
    1: (6.26, 1.44, 26.77, 0.79, 11.33, 12.42, 6.29, 2.9, 3.977979),
    2: (24.42, 2.7, 7.07, 15.09, 3.01, 6.44, 2.87, 6.32, 3.982698),
    3: (61.27, 3.0, 2.8, 20.11, 2.73, 1.69, 8.55, 0.64, 4.001107),
}

ASPHERES = {  # surface: K, A5, A6, A7
    15: (-0.7393, 1.966e-06, 0.0, 3.501e-08),
    16: (-211.2, 1.275e-05, 0.0, -2.919e-08),
}  # fmt: skip


def rows(d5, d13, d14, d25, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.93, 1.5, (1.84666, 23.9)),  # 1
        (22.066, 4.38, (1.48749, 70.2)),
        (-327.223, 0.17, None),
        (21.463, 2.62, (1.60311, 60.6)),
        (72.302, d5, None),  # 5
        (82.209, 0.63, (1.883, 40.8)),
        (9.524, 1.24, None),
        (27.577, 0.55, (1.834, 37.2)),
        (8.082, 2.74, None),
        (-14.901, 0.55, (1.63854, 55.4)),  # 10
        (413.057, 0.17, None),
        (19.743, 2.25, (1.92286, 18.9)),
        (-81.702, d13, None),
        (0.0, d14, None),  # 14: stop
        (11.451, 3.95, (1.58313, 59.4)),  # 15
        (-62.934, 0.59, None),
        (37.988, 1.98, (1.48749, 70.2)),
        (-70.097, 0.2, None),
        (20.607, 0.65, (2.00069, 25.5)),
        (9.143, 0.61, None),  # 20
        (11.454, 4.11, (1.48749, 70.2)),
        (-18.823, 0.95, None),
        (-33.365, 1.44, (1.83481, 42.7)),
        (-13.232, 0.55, (1.62299, 58.2)),
        (11.743, d25, None),  # 25
        (13.6, 3.1, (1.7725, 49.6)),
        (-16.617, 0.55, (1.84666, 23.9)),
        (-122.927, d28, None),
        (0.0, 1.94, (1.51633, 64.1)),
        (0.0, d30, None),  # 30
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
