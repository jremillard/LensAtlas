"""US8614854B2/example-2: zoom lens, 19 elements, 102.2 to 390.01 mm, f/4.1 to 5.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d19, d26, d34
    1: (102.2, 4.1, 11.95, 4.3, 28.74, 6.73, 26.03, 19.98, 51.229908),
    2: (200.0, 4.55, 6.17, 35.0, 9.52, 33.56, 18.42, 16.74, 54.425597),
    3: (390.01, 5.9, 3.18, 64.3, 1.28, 50.14, 10.08, 1.3, 69.855719),
}


def rows(d5, d10, d16, d19, d26, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.245, 8.24, (1.48749, 70.2)),  # 1
        (818.546, 8.56, None),
        (112.24, 2.4, (1.65412, 39.7)),
        (57.0, 12.49, (1.497, 81.5)),
        (460.632, d5, None),  # 5
        (-134.957, 1.3, (1.83481, 42.7)),
        (73.912, 3.44, None),
        (-169.877, 1.2, (1.63854, 55.4)),
        (49.778, 4.29, (1.84666, 23.8)),
        (384.898, d10, None),  # 10
        (94.644, 5.25, (1.497, 81.5)),
        (-65.896, 1.39, None),
        (142.384, 4.98, (1.60311, 60.6)),
        (-49.084, 1.3, (1.85026, 32.3)),
        (-219.291, 1.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-56.853, 1.2, (1.70154, 41.2)),
        (42.487, 3.72, (1.80518, 25.4)),
        (2312.557, d19, None),
        (-237.307, 3.24, (1.6968, 55.5)),  # 20
        (-56.242, 0.15, None),
        (93.548, 5.62, (1.60311, 60.6)),
        (-48.146, 1.2, (1.84666, 23.8)),
        (-267.638, 0.15, None),
        (54.136, 2.69, (1.7725, 49.6)),  # 25
        (111.893, d26, None),
        (69.759, 1.2, (1.883, 40.8)),
        (27.923, 3.63, None),
        (-812.233, 3.73, (1.80518, 25.4)),
        (-35.322, 0.15, None),  # 30
        (-33.777, 1.2, (1.883, 40.8)),
        (84.416, 3.29, None),
        (52.523, 4.16, (1.69895, 30.1)),
        (347.061, d34, None),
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
