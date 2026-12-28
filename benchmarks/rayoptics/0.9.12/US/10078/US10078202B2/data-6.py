"""US10078202B2/data-6: zoom lens, 23 elements, 72 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d6, d10, d17, d22
    1: (72.0, 2.9, 16.72, 6.18, 1.58, 29.79, 19.56),
    2: (135.0, 2.9, 9.1, 31.55, 8.86, 15.19, 1.5),
    3: (194.0, 2.9, 6.36, 39.07, 12.05, 1.5, 4.48),
}


def rows(d6, d10, d17, d22):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (245.376, 1.8, (1.66998, 39.3)),  # 1
        (105.515, 1.23, None),
        (125.813, 9.16, (1.497, 81.5)),
        (-298.52, 0.15, None),
        (70.351, 6.91, (1.497, 81.5)),  # 5
        (163.82, d6, None),
        (50.753, 1.8, (1.84666, 23.8)),
        (40.85, 1.03, None),
        (45.701, 7.79, (1.497, 81.5)),
        (14640.067, d10, None),  # 10
        (494.77, 1.2, (1.804, 46.6)),
        (33.19, 6.01, None),
        (-86.852, 5.24, (1.497, 81.5)),
        (36.971, 5.23, (1.84666, 23.8)),
        (511.778, 2.86, None),  # 15
        (-57.664, 1.25, (1.804, 46.6)),
        (1933.632, d17, None),
        (257.322, 4.28, (1.804, 46.6)),
        (-91.996, 0.15, None),
        (412.434, 5.58, (1.497, 81.5)),  # 20
        (-49.191, 1.2, (1.834, 37.2)),
        (-142.777, d22, None),
        (0.0, 0.39, None),  # 23: stop
        (56.647, 3.93, (1.7725, 49.6)),
        (143.379, 0.15, None),  # 25
        (45.975, 4.75, (1.7725, 49.6)),
        (63.538, 1.84, None),
        (334.076, 1.5, (1.74, 28.3)),
        (33.966, 5.99, (1.497, 81.5)),
        (-1299.269, 2.0, None),  # 30
        (119.244, 4.97, (1.80518, 25.4)),
        (-56.448, 1.2, (1.59551, 39.2)),
        (34.651, 4.39, None),
        (-65.294, 1.2, (1.744, 44.8)),
        (-443.105, 4.94, None),  # 35
        (552.461, 5.14, (1.83481, 42.7)),
        (-64.237, 0.15, None),
        (234.299, 7.98, (1.53996, 59.5)),
        (-32.344, 1.5, (1.834, 37.2)),
        (-540.946, 15.23, None),  # 40
        (80.918, 4.53, (1.7725, 49.6)),
        (294.18, 54.0, None),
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
