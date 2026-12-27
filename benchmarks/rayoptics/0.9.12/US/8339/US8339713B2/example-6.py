"""US8339713B2/example-6: zoom lens, 19 elements, 56.09 to 293.89 mm, f/4.56 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d30, d32, d34
    1: (56.09, 4.56, 14.9, 3.83, 40.36, 4.2, 7.03, 6.91, 40.599194),
    2: (132.0, 5.05, None, 40.6, 23.25, 4.21, 5.69, 7.02, 49.449221),
    3: (293.89, 5.88, None, 53.09, 2.4, 7.8, 4.85, 5.45, 72.674665),
}


def rows(d5, d10, d23, d30, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (146.7305, 4.4, (1.5168, 64.1)),  # 1
        (-1290.528, 0.2, None),
        (85.1613, 2.0, (1.78472, 25.68)),
        (56.8668, 8.2, (1.497, 81.54)),
        (-2366.3385, d5, None),  # 5
        (-189.3057, 1.2, (1.741, 52.67)),
        (20.6513, 4.02, (1.84666, 23.78)),
        (52.5648, 3.4, None),
        (-55.8119, 1.2, (1.804, 46.57)),
        (222.3881, d10, None),  # 10
        (-104.2306, 2.08, (1.54339, 65.18)),
        (-64.0241, 0.2, None),
        (0.0, 0.2, None),  # 13: stop
        (44.2255, 3.63, (1.6726, 51.95)),
        (-369.7253, 1.0, (1.76182, 26.56)),  # 15
        (-517.6143, 0.2, None),
        (67.4152, 2.53, (1.48749, 70.41)),
        (368.1426, 0.2, None),
        (41.1878, 4.35, (1.497, 81.54)),
        (-65.7583, 1.2, (1.90366, 31.27)),  # 20
        (40.4588, 0.2, None),
        (34.4006, 3.62, (1.48749, 70.41)),
        (-306.2846, d23, None),
        (169.9117, 2.87, (1.48749, 70.41)),
        (-49.3144, 0.2, None),  # 25
        (-58.5646, 1.0, (1.741, 52.67)),
        (23.8176, 2.53, (1.9503, 29.37)),
        (41.3244, 7.88, None),
        (27.0, 5.49, (1.795, 45.29)),
        (24.5831, d30, None),  # 30
        (50.7215, 3.42, (1.67687, 31.64)),
        (-78.437, d32, None),
        (-23.3861, 1.0, (1.801, 34.96)),
        (-48.3317, d34, None),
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
