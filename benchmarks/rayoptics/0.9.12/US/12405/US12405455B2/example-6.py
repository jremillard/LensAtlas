"""US12405455B2/example-6: zoom lens, 24 elements, 11 to 440 mm, f/2.1 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d12, d18, d20, d23, d27
    1: (11.0, 2.1, 26.57, 10.0, 1.43, 125.3, 10.04, 3.5),
    2: (218.22, 2.1, 1.44, 108.86, 6.19, 2.96, 17.8, 14.46),
    3: (440.0, 4.1, 0.72, 113.65, 11.14, 22.17, 2.3, 1.0),
}


def rows(d12, d18, d20, d23, d27):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (234.095, 7.49, (1.43387, 95.1)),  # 1
        (744.347, 1.0, None),
        (611.406, 3.0, (1.801, 35)),
        (179.646, 1.07, None),
        (180.854, 14.73, (1.43387, 95.1)),  # 5
        (-616.575, 11.15, None),
        (206.49, 7.85, (1.43387, 95.1)),
        (1434.65, 0.2, None),
        (143.338, 5.46, (1.43387, 95.1)),
        (229.576, 0.2, None),  # 10
        (118.792, 8.23, (1.43387, 95.1)),
        (293.076, d12, None),
        (157.514, 1.0, (1.834, 37.2)),
        (27.285, 8.17, None),
        (-53.185, 0.9, (1.7725, 49.6)),  # 15
        (48.123, 0.7, None),
        (39.025, 7.61, (1.8081, 22.8)),
        (-58.658, d18, None),
        (-36.219, 1.1, (1.7725, 49.6)),
        (-16640.477, d20, None),  # 20
        (-62.809, 1.3, (1.713, 53.9)),
        (37.542, 3.41, (1.834, 37.2)),
        (123.493, d23, None),
        (622.004, 3.95, (1.74951, 35.3)),
        (-65.214, 1.0, None),  # 25
        (-78.813, 1.53, (1.51823, 58.9)),
        (-74.268, d27, None),
        (0.0, 1.0, None),  # 28: stop
        (91.777, 9.43, (1.74951, 35.3)),
        (-37.804, 1.5, (2.001, 29.1)),  # 30
        (174.214, 1.0, None),
        (84.52, 8.31, (1.48749, 70.2)),
        (-39.356, 1.5, (1.883, 40.8)),
        (-60.994, 50.0, None),
        (163.915, 4.64, (1.51742, 52.4)),  # 35
        (-55.32, 2.54, None),
        (36.082, 1.2, (1.7859, 44.2)),
        (15.322, 6.5, (1.51742, 52.4)),
        (69.483, 2.01, None),
        (100.129, 5.44, (1.54814, 45.8)),  # 40
        (-2364.899, 1.2, (1.7725, 49.6)),
        (29.077, 0.67, None),
        (20.807, 4.04, (1.497, 81.5)),
        (614.656, 3.8, None),
        (0.0, 34.37, (1.60859, 46.4)),  # 45
        (0.0, 13.75, (1.5168, 64.2)),
        (0.0, 7.9, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
