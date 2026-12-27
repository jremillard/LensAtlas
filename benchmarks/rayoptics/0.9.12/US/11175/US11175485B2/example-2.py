"""US11175485B2/example-2: zoom lens, 18 elements, 72.1 to 292 mm, f/4.53 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d25, d29, d33
    1: (72.1, 4.53, 16.99, 2.861, 5.727, 30.5, 2.246, 22.411, 39.118806),
    2: (100.0, 4.89, None, 18.057, 5.812, 23.259, 3.634, 21.023, 46.275056),
    3: (292.0, 5.88, None, 57.861, 6.883, 2.0, 3.634, 21.023, 66.455819),
}


def rows(d5, d11, d13, d25, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (107.5723, 4.6, (1.48749, 70.32)),  # 1
        (0.0, 0.2, None),
        (96.9007, 1.8, (1.62004, 36.4)),
        (47.8324, 7.2, (1.497, 81.61)),
        (361.3792, d5, None),  # 5
        (139.8663, 1.7, (1.6968, 55.52)),
        (33.7621, 6.806, None),
        (33.5312, 5.5, (1.78472, 25.64)),
        (-139.8348, 0.637, None),
        (-492.062, 1.3, (1.804, 46.6)),  # 10
        (35.1115, d11, None),
        (-34.6163, 1.2, (1.834, 37.18)),
        (-377.1306, d13, None),
        (74.8969, 1.2, (1.801, 34.92)),
        (31.6202, 5.9, (1.64, 60.19)),  # 15
        (-69.0444, 1.5, None),
        (34.2668, 6.0, (1.48749, 70.32)),
        (-42.8334, 1.3, (1.8061, 40.97)),
        (434.9585, 2.7, None),
        (0.0, 14.312, None),  # 20: stop
        (350.0, 1.2, (1.834, 37.18)),
        (30.4007, 4.8, (1.5168, 63.88)),
        (-98.0361, 0.2, None),
        (68.9306, 2.8, (1.801, 34.92)),
        (-129.3404, d25, None),  # 25
        (-90.5065, 2.2, (1.80518, 25.45)),
        (-44.1796, 6.5, None),
        (-37.6907, 1.0, (1.7725, 49.62)),
        (68.3, d29, None),
        (-24.5545, 1.4, (1.62004, 36.4)),  # 30
        (-41.707, 0.2, None),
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
