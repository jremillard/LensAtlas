"""US11860348B2/example-7: zoom lens, 22 elements, 205.01 to 389.96 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d7, d13, d17, d33, d36
    1: (205.01, 4.1, 6.02, 2.25, 7.2, 45.56, 3.09, 72.56),
    2: (281.28, 4.1, 4.4, 27.33, 3.69, 23.99, 4.83, 70.82),
    3: (389.96, 4.1, 3.18, 52.64, 1.0, 1.37, 3.08, 72.57),
}


def rows(d7, d13, d17, d33, d36):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (400.0, 5.6, (1.59349, 67)),  # 1
        (0.0, 0.3, None),
        (154.576, 9.97, (1.43387, 95.1)),
        (-1622.495, 43.14, None),
        (122.825, 9.47, (1.43875, 94.7)),  # 5
        (-328.709, 2.4, (1.6134, 44.3)),
        (126.402, d7, None),
        (129.51, 3.49, (1.48749, 70.2)),
        (209.619, 6.88, None),
        (147.953, 1.8, (1.54072, 47.2)),  # 10
        (48.454, 7.56, None),
        (-127.286, 1.7, (1.53775, 74.7)),
        (218.082, d13, None),
        (70.892, 3.96, (1.85478, 24.8)),
        (213.26, 3.27, None),  # 15
        (-134.064, 1.8, (1.59282, 68.6)),
        (155.534, d17, None),
        (115.739, 4.42, (1.497, 81.5)),
        (-428.709, 0.14, None),
        (58.479, 5.23, (1.497, 81.5)),  # 20
        (233.567, 19.97, None),
        (0.0, 0.01, None),  # 22: stop
        (90.337, 2.91, (1.497, 81.5)),
        (205.595, 1.25, None),
        (-978.689, 2.0, (1.8707, 40.7)),  # 25
        (56.242, 2.53, None),
        (92.105, 1.8, (1.92286, 20.9)),
        (64.222, 5.6, (1.497, 81.5)),
        (-136.344, 0.15, None),
        (96.638, 2.69, (1.90366, 31.3)),  # 30
        (330.341, 0.96, None),
        (53.9, 3.96, (1.48749, 70.2)),
        (162.524, d33, None),
        (-674.987, 3.17, (1.85478, 24.8)),
        (-68.844, 1.3, (1.7495, 35.3)),  # 35
        (60.778, d36, None),
        (123.6, 1.98, (1.497, 81.5)),
        (66.985, 9.94, None),
        (77.72, 7.14, (1.6134, 44.3)),
        (-111.444, 15.91, None),  # 40
        (-89.491, 1.98, (1.497, 81.5)),
        (156.732, 39.99, None),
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
