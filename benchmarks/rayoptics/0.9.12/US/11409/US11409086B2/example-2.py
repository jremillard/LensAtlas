"""US11409086B2/example-2: zoom lens, 16 elements, 51.51 to 242.88 mm, f/4.59 to 6.31. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d25, d29
    1: (51.51, 4.59, 15.9, 11.8, 38.397, 3.618, 33.903, 12.355),
    2: (84.96, 4.86, 9.4, 38.203, 24.496, 6.802, 28.525, 16.729),
    3: (242.88, 6.31, 3.3, 72.641, 3.0, 3.0, 25.366, 38.705),
}


def rows(d5, d10, d22, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.8967, 4.243, (1.5168, 64.1)),  # 1
        (-1137.6031, 0.2, None),
        (120.6727, 2.3, (1.60342, 38)),
        (42.5147, 6.3, (1.48749, 70.3)),
        (337.4342, d5, None),  # 5
        (-92.8957, 1.45, (1.744, 44.8)),
        (62.4693, 1.456, None),
        (-77.4838, 1.45, (1.79952, 42.1)),
        (30.8383, 2.78, (1.92286, 20.9)),
        (338.7158, d10, None),  # 10
        (-904.0666, 2.214, (1.8061, 41)),
        (-46.9925, 0.1, None),
        (44.2983, 4.1, (1.497, 81.6)),
        (-29.1974, 1.3, (2.001, 29.1)),
        (-197.751, 2.0, None),  # 15
        (0.0, 15.5, None),  # 16: stop
        (84.8992, 1.3, (1.85026, 32.4)),
        (48.6454, 0.47, None),
        (99.43, 2.868, (1.62299, 58.1)),
        (-37.9933, 0.1, None),  # 20
        (61.3497, 1.602, (1.48749, 70.3)),
        (200.0, d22, None),
        (41.4938, 2.75, (1.79504, 28.7)),
        (-39.9728, 1.4, (1.8044, 39.6)),
        (23.3674, d25, None),  # 25
        (-52.3202, 2.766, (1.53172, 48.8)),
        (-24.7888, 0.609, None),
        (-27.8155, 1.15, (1.834, 37.2)),
        (-121.0438, d29, None),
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
