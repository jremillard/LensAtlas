"""US11175485B2/example-5: zoom lens, 18 elements, 72.1 to 292 mm, f/4.57 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d29, d33
    1: (72.1, 4.57, 16.62, 2.0, 41.783, 2.0, 14.999, 38.521931),
    2: (99.9, 4.79, 11.91, 22.163, 30.929, 3.259, 13.74, 42.039484),
    3: (292.0, 5.88, 4.12, 69.63, 2.0, 2.0, 14.999, 60.517731),
}


def rows(d5, d14, d25, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (121.1094, 4.98, (1.48749, 70.31)),  # 1
        (474.6427, 0.2, None),
        (104.911, 1.7, (1.834, 37.18)),
        (63.9583, 9.069, (1.497, 81.73)),
        (-1816.1542, d5, None),  # 5
        (153.9285, 1.0, (1.834, 37.18)),
        (37.013, 9.18, None),
        (41.8122, 5.321, (1.80518, 25.45)),
        (-148.0087, 1.552, None),
        (-153.0936, 1.0, (1.90366, 31.27)),  # 10
        (74.4958, 4.888, None),
        (-65.0702, 1.0, (1.6968, 55.52)),
        (35.9839, 3.31, (1.834, 37.18)),
        (121.5659, d14, None),
        (85.1793, 3.534, (1.804, 46.6)),  # 15
        (-101.3301, 0.2, None),
        (38.989, 5.033, (1.497, 81.73)),
        (-62.2191, 1.2, (1.95, 29.37)),
        (378.6744, 1.198, None),
        (0.0, 19.885, None),  # 20: stop
        (44.8832, 1.2, (1.85026, 32.35)),
        (20.5002, 4.485, (1.5168, 63.88)),
        (-586.4581, 0.2, None),
        (64.4878, 2.563, (1.62004, 36.4)),
        (-357.2881, d25, None),  # 25
        (-801.603, 2.383, (1.80518, 25.45)),
        (-50.3151, 1.298, None),
        (-57.1873, 1.0, (1.7725, 49.62)),
        (26.1668, d29, None),
        (-21.0, 1.3, (1.7725, 49.62)),  # 30
        (-28.8136, 0.2, None),
        (58.9647, 3.137, (1.62004, 36.4)),
        (524.5289, d33, None),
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
