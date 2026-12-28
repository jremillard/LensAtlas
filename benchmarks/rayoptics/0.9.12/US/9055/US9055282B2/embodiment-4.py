"""US9055282B2/embodiment-4: zoom lens, 30 elements, -8.5 to -127.5 mm, f/1.7 to 2.1. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d12, d20, d23, d62
    1: (-8.5, 1.7, 32.91, 0.8, 44.49, 6.2, 7.32092),
    2: (-17.0, 1.7, 17.93, 19.24, 23.25, 8.99, 7.32591),
    3: (-34.0, 1.7, 9.19, 31.64, 9.39, 10.45, 7.331359),
    4: (-68.0, 1.7, 4.62, 39.85, 3.47, 8.17, 7.320646),
    5: (-127.5, 2.1, 2.47, 44.35, 6.23, 0.9, 7.339531),
}


def rows(d12, d20, d23, d62):
    """Surfaces 1 to 62: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-255.551, 2.5, (1.74, 31.7)),  # 1
        (116.017, 3.32, None),
        (159.478, 10.66, (1.43875, 95)),
        (-169.489, 5.96, None),
        (131.149, 2.2, (1.6134, 44.3)),  # 5
        (75.618, 0.02, None),
        (75.377, 12.37, (1.43875, 95)),
        (-525.485, 0.15, None),
        (93.787, 10.38, (1.603, 65.5)),
        (-299.831, 0.15, None),  # 10
        (54.733, 5.4, (1.72916, 54.7)),
        (92.732, d12, None),
        (48.885, 0.9, (1.883, 40.8)),
        (17.522, 4.68, None),
        (-53.332, 0.8, (1.816, 46.6)),  # 15
        (25.118, 4.28, None),
        (28.654, 4.15, (1.81786, 23.7)),
        (-53.487, 0.59, None),
        (-34.766, 0.8, (1.7725, 49.6)),
        (88.499, d20, None),  # 20
        (-27.616, 0.9, (1.7725, 49.6)),
        (43.086, 2.42, (1.84666, 23.9)),
        (-481.564, d23, None),
        (0.0, 1.1, None),  # 24: stop
        (231.826, 3.56, (1.51742, 52.4)),  # 25
        (-46.618, 0.2, None),
        (168.01, 3.04, (1.51742, 52.4)),
        (-81.919, 0.2, None),
        (69.136, 6.07, (1.51742, 52.4)),
        (-30.903, 1.3, (1.816, 46.6)),  # 30
        (-320.915, 32.0, None),
        (49.972, 6.3, (1.48749, 70.2)),
        (-48.901, 0.2, None),
        (-289.282, 1.4, (1.834, 37.2)),
        (28.438, 6.0, (1.50137, 56.4)),  # 35
        (782.437, 0.2, None),
        (68.152, 6.91, (1.48749, 70.2)),
        (-25.893, 1.4, (1.834, 37.2)),
        (-65.266, 0.2, None),
        (40.256, 4.43, (1.51112, 60.5)),  # 40
        (-609.03, 29.82, None),
        (0.0, 13.08, None),
        (-21.218, 22.05, (1.497, 81.5)),
        (-21.7, 0.38, None),
        (84.055, 4.74, (1.6968, 55.5)),  # 45
        (-76.739, 1.0, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 17.72, None),
        (0.0, 16.85, None),
        (-13.781, 9.7, (1.54814, 45.8)),  # 50
        (-13.443, 1.0, (1.71736, 29.5)),
        (-16.951, 0.38, None),
        (-368.923, 1.0, (1.801, 35)),
        (28.478, 7.55, (1.48749, 70.2)),
        (-48.48, 0.64, None),  # 55
        (42.309, 5.77, (1.497, 81.5)),
        (-102.371, 0.5, None),
        (32.789, 6.49, (1.497, 81.5)),
        (276.703, 5.0, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 60
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, d62, None),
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
