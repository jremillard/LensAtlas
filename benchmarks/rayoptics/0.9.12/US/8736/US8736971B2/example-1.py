"""US8736971B2/example-1: zoom lens, 18 elements, 24.7 to 67.88 mm, f/2.91. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d16, d25, d33
    1: (24.7, 2.91, 41.22, 2.74, 13.37, 8.39, 38.09),
    2: (34.8, 2.91, 31.87, 11.28, 7.7, 4.61, 46.23),
    3: (67.88, 2.91, 17.68, 28.55, 0.23, 0.73, 63.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.07504e-05, -1.68182e-08, 5.19696e-11, -1.28132e-13, 1.92909e-16),
    22: (0.0, -5.10421e-06, -1.20819e-08, 3.26627e-11, -2.21138e-13, 1.55087e-16),
    30: (0.0, 2.20799e-05, -1.49034e-07, 4.35698e-10, -6.2432e-13, 1.78997e-16),
    31: (0.0, 3.71266e-05, -1.32679e-07, 3.36842e-10, -2.39584e-13, -4.74998e-16),
}  # fmt: skip


def rows(d5, d16, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (216.045, 2.1, (1.92286, 18.9)),  # 1
        (84.115, 5.93, (1.83481, 42.7)),
        (332.605, 0.15, None),
        (52.943, 6.27, (1.83481, 42.7)),
        (121.076, d5, None),  # 5
        (88.86, 0.05, (1.52421, 51.4)),
        (63.222, 1.45, (1.883, 40.8)),
        (15.982, 8.56, None),
        (-43.31, 1.15, (1.59522, 67.7)),
        (21.252, 4.07, (1.883, 40.8)),  # 10
        (62.227, 1.16, None),
        (103.049, 3.77, (1.5927, 35.3)),
        (-56.438, 1.67, None),
        (-24.379, 1.15, (1.72916, 54.7)),
        (253.018, 2.8, (1.84666, 23.9)),  # 15
        (-61.103, d16, None),
        (0.0, 1.9, None),
        (0.0, 0.0, None),  # 18: stop
        (27.371, 1.45, (1.91082, 35.3)),
        (22.146, 11.86, (1.497, 81.5)),  # 20
        (-50.936, 0.2, None),
        (48.675, 2.3, (1.59522, 67.7)),
        (80.867, 4.31, None),
        (-39.283, 1.4, (1.83481, 42.7)),
        (-167.482, d25, None),  # 25
        (32.964, 8.16, (1.43875, 94.9)),
        (-58.829, 0.15, None),
        (39.932, 6.23, (1.497, 81.5)),
        (-78.274, 1.94, None),
        (-58.014, 2.81, (1.85006, 40.2)),  # 30
        (62.716, 2.64, None),
        (310.584, 3.89, (1.497, 81.5)),
        (-56.805, d33, None),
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
