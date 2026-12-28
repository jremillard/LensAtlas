"""US11822064B2/example-2: zoom lens, 16 elements, 73 to 195 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d11, d17, d22, d25, d27, d29
    1: (73.0, 2.88, 16.51, 3.83, 35.16, 6.96, 4.53, 10.36, 6.76, 18.85, 13.78),
    2: (135.0, 2.88, 9.1, 52.89, 12.5, 7.19, 4.3, 6.94, 10.18, 11.72, 20.91),
    3: (195.0, 2.88, 6.33, 75.63, 2.0, 2.0, 9.49, 2.0, 15.12, 4.77, 27.87),
}


def rows(d5, d10, d11, d17, d22, d25, d27, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (82.966, 2.9, (2.00069, 25.5)),  # 1
        (69.557, 10.16, (1.43875, 94.7)),
        (2233.248, 1.0, None),
        (153.356, 3.58, (1.53775, 74.7)),
        (389.429, d5, None),  # 5
        (-322.755, 1.5, (1.54072, 47.2)),
        (61.557, 6.16, None),
        (-83.812, 1.5, (1.56384, 60.7)),
        (65.479, 3.16, (2.00069, 25.5)),
        (304.05, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (65.027, 4.8, (1.8515, 40.8)),
        (-138.057, 1.77, None),
        (-51.477, 1.5, (1.74077, 27.8)),
        (61.753, 0.2, None),  # 15
        (51.535, 3.48, (1.883, 40.8)),
        (194.91, d17, None),
        (-402.524, 3.64, (2.0033, 28.3)),
        (-54.926, 0.2, None),
        (51.153, 7.06, (1.60311, 60.6)),  # 20
        (-39.556, 1.7, (2.00069, 25.5)),
        (379.488, d22, None),
        (236.282, 5.17, (1.92286, 20.9)),
        (-31.12, 1.3, (1.90525, 35)),
        (31.079, d25, None),  # 25
        (43.402, 9.23, (1.51633, 64.1)),
        (-46.442, d27, None),
        (-51.385, 1.8, (1.90043, 37.4)),
        (-293.245, d29, None),
        (0.0, 0.2, (1.51633, 64.1)),  # 30
        (0.0, 6.02, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
