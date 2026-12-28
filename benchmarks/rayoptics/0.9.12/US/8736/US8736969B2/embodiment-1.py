"""US8736969B2/embodiment-1: zoom lens, 23 elements, 10 to 399.99 mm, f/2.2 to 3.8. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d10, d18, d21, d25
    1: (10.0, 2.2, 28.81, 0.63, 94.99, 27.08, 0.1),
    2: (399.99, 3.8, 0.79, 91.94, 16.82, 1.96, 12.08),
}


def rows(d10, d18, d21, d25):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1166.816, 3.0, (1.83481, 42.7)),  # 1
        (166.342, 0.83, None),
        (170.369, 15.49, (1.43387, 95.1)),
        (-292.041, 6.9, None),
        (173.555, 13.91, (1.43387, 95.1)),  # 5
        (-514.293, 0.2, None),
        (126.682, 12.64, (1.43387, 95.1)),
        (1169.451, 0.2, None),
        (93.913, 10.85, (1.43387, 95.1)),
        (222.567, d10, None),  # 10
        (192.986, 1.0, (1.883, 40.8)),
        (27.675, 6.82, None),
        (-47.818, 0.9, (1.816, 46.6)),
        (55.821, 2.07, None),
        (90.02, 5.71, (1.80809, 22.8)),  # 15
        (-46.847, 0.28, None),
        (-66.47, 1.1, (1.816, 46.6)),
        (-572.2, d18, None),
        (-48.99, 1.3, (1.717, 47.9)),
        (41.188, 3.0, (1.84649, 23.9)),  # 20
        (236.835, d21, None),
        (270.872, 5.11, (1.62041, 60.3)),
        (-53.865, 0.1, None),
        (205.65, 4.22, (1.51633, 64.1)),
        (-86.017, d25, None),  # 25
        (0.0, 1.52, None),  # 26: stop
        (50.115, 4.25, (1.48749, 70.2)),
        (475.071, 1.3, (1.6398, 34.5)),
        (129.801, 2.99, None),
        (38.064, 8.54, (1.48749, 70.2)),  # 30
        (-44.223, 1.5, (1.883, 40.8)),
        (32.794, 50.0, None),
        (-112.761, 3.6, (1.48749, 70.2)),
        (-34.148, 2.0, None),
        (100.011, 1.2, (1.7859, 44.2)),  # 35
        (28.006, 5.79, (1.51742, 52.4)),
        (-77.193, 0.26, None),
        (54.367, 5.43, (1.51742, 52.4)),
        (-50.521, 1.2, (1.83481, 42.7)),
        (63.496, 1.6, None),  # 40
        (86.922, 4.01, (1.48749, 70.2)),
        (-52.503, 3.8, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 7.88, None),  # 45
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
