"""US8736969B2/embodiment-3: zoom lens, 22 elements, 11 to 396 mm, f/2.2 to 3.38. RayOptics 0.9.12.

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
    1: (11.0, 2.2, 26.57, 0.49, 168.9, 16.53, 2.29),
    2: (396.0, 3.38, 0.8, 168.59, 7.41, 5.24, 6.97),
}


def rows(d10, d18, d21, d25):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-6470.438, 4.65, (1.83481, 42.7)),  # 1
        (263.789, 0.41, None),
        (257.191, 21.87, (1.43387, 95.1)),
        (-302.578, 19.0, None),
        (621.481, 7.9, (1.43387, 95.1)),  # 5
        (-1303.007, 0.31, None),
        (309.039, 8.29, (1.43387, 95.1)),
        (2256.312, 0.31, None),
        (123.648, 12.21, (1.43387, 95.1)),
        (354.946, d10, None),  # 10
        (73.35, 1.52, (1.883, 40.8)),
        (33.14, 10.5, None),
        (-62.561, 1.37, (1.816, 46.6)),
        (795.04, 0.12, None),
        (379.309, 6.48, (1.80809, 22.8)),  # 15
        (-44.844, 1.05, None),
        (-42.112, 1.67, (1.816, 46.6)),
        (-869.744, d18, None),
        (-50.6, 1.3, (1.717, 47.9)),
        (52.827, 4.68, (1.84649, 23.9)),  # 20
        (257.215, d21, None),
        (169.314, 6.97, (1.62041, 60.3)),
        (-65.411, 0.15, None),
        (165.633, 6.27, (1.51633, 64.1)),
        (-81.067, d25, None),  # 25
        (0.0, 3.0, None),  # 26: stop
        (35.669, 4.73, (1.48749, 70.2)),
        (173.744, 1.3, (1.6398, 34.5)),
        (71.458, 2.98, None),
        (84.57, 5.43, (1.48749, 70.2)),  # 30
        (-40.308, 1.5, (1.883, 40.8)),
        (53.151, 48.0, None),
        (-103.809, 3.77, (1.497, 81.5)),
        (-33.997, 0.47, None),
        (68.848, 3.15, (1.51742, 52.4)),  # 35
        (257.071, 1.47, None),
        (23.946, 6.16, (1.51742, 52.4)),
        (-119.197, 1.2, (1.83481, 42.7)),
        (25.438, 2.02, None),
        (37.34, 3.52, (1.48749, 70.2)),  # 40
        (460.304, 3.8, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 7.72, None),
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
