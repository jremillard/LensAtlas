"""US11175485B2/example-3: zoom lens, 18 elements, 72.1 to 292 mm, f/4.49 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d25, d29, d33
    1: (72.1, 4.49, 16.99, 5.981, 30.0, 14.365, 2.202, 21.004, 39.117252),
    2: (100.0, 4.85, None, 21.51, 23.014, 14.107, 3.476, 19.988, 46.102328),
    3: (292.0, 5.88, None, 61.535, 2.0, 14.196, 3.676, 19.7, 67.107365),
}


def rows(d5, d13, d20, d25, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (106.7563, 4.6, (1.48749, 70.32)),  # 1
        (0.0, 0.2, None),
        (99.4635, 1.8, (1.62004, 36.4)),
        (49.2336, 7.2, (1.497, 81.61)),
        (332.7367, d5, None),  # 5
        (152.383, 1.7, (1.6968, 55.52)),
        (31.0229, 5.695, None),
        (32.0867, 5.5, (1.78472, 25.64)),
        (-139.5695, 1.399, None),
        (-403.4713, 1.3, (1.7725, 49.62)),  # 10
        (33.8214, 4.3, None),
        (-34.0003, 1.2, (1.85026, 32.35)),
        (-235.0206, d13, None),
        (69.3622, 1.2, (1.801, 34.92)),
        (29.842, 5.9, (1.64, 60.19)),  # 15
        (-71.2277, 1.5, None),
        (34.4997, 6.0, (1.48749, 70.32)),
        (-43.1246, 1.3, (1.8061, 40.97)),
        (382.2412, 2.7, None),
        (0.0, d20, None),  # 20: stop
        (350.0, 1.2, (1.834, 37.18)),
        (30.6178, 4.8, (1.5168, 63.88)),
        (-88.2508, 0.2, None),
        (66.4312, 2.8, (1.801, 34.92)),
        (-142.7832, d25, None),  # 25
        (-93.6206, 2.2, (1.80518, 25.45)),
        (-44.3477, 6.5, None),
        (-37.1859, 1.0, (1.7725, 49.62)),
        (68.3, d29, None),
        (-24.9508, 1.4, (1.62004, 36.4)),  # 30
        (-42.7086, 0.2, None),
        (106.0, 3.8, (1.67003, 47.14)),
        (-106.0, d33, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
