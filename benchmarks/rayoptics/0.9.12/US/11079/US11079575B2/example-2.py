"""US11079575B2/example-2: zoom lens, 20 elements, 72 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d29, d38
    1: (72.0, 2.9, 10.75, 1.5, 56.701, 24.968, 3.434, 53.834013),
    2: (135.0, 2.9, None, 37.617, 20.584, 21.322, 7.08, 53.834556),
    3: (194.0, 2.9, None, 56.701, 1.5, 24.968, 3.434, 53.835818),
}


def rows(d5, d13, d24, d29, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (168.091, 2.8, (1.84666, 23.8)),  # 1
        (113.985, 7.6, (1.49782, 82.57)),
        (-1342.958, 0.1, None),
        (105.542, 6.5, (1.49782, 82.57)),
        (756.079, d5, None),  # 5
        (93.277, 1.8, (1.713, 53.96)),
        (35.899, 7.963, None),
        (-123.058, 1.8, (1.51742, 52.2)),
        (88.115, 0.1, None),
        (55.675, 4.15, (1.84666, 23.8)),  # 10
        (239.18, 3.827, None),
        (-60.29, 1.8, (1.51823, 58.82)),
        (-401.012, d13, None),
        (0.0, 2.5, None),  # 14: stop
        (125.38, 3.57, (1.83481, 42.73)),  # 15
        (-451.692, 0.1, None),
        (60.877, 4.36, (1.59319, 67.9)),
        (373.299, 0.1, None),
        (40.071, 4.9, (1.49782, 82.57)),
        (128.851, 0.987, None),  # 20
        (370.6, 1.8, (1.68893, 31.16)),
        (32.352, 0.1, None),
        (26.342, 4.24, (1.84666, 23.8)),
        (25.137, d24, None),
        (97.606, 6.18, (1.49782, 82.57)),  # 25
        (-39.284, 2.0, (1.90366, 31.27)),
        (-123.125, 4.984, None),
        (183.032, 3.72, (1.883, 40.66)),
        (-106.025, d29, None),
        (77.498, 3.75, (1.84666, 23.8)),  # 30
        (-155.434, 1.5, (1.90265, 35.72)),
        (37.559, 2.958, None),
        (-5844.463, 1.5, (1.49782, 82.57)),
        (69.608, 5.05, None),
        (5387.656, 2.8, (1.62299, 58.12)),  # 35
        (-112.327, 0.1, None),
        (40.488, 3.35, (1.49782, 82.57)),
        (72.067, d38, None),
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
