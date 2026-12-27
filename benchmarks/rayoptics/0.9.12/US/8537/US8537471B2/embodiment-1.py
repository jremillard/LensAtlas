"""US8537471B2/embodiment-1: zoom lens, 19 elements, 102.94 to 290.937 mm, f/4.1 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d19, d31, d33
    1: (102.9396, 4.10028, 5.8815, 11.1878, 5.5157, 21.0784, 14.1713, 7.4562, 16.010974),
    2: (173.1271, 5.2001, None, 36.2227, 8.8553, 10.2667, 8.5166, 20.4862, 16.042375),
    3: (290.9371, 5.77061, None, 56.534, 6.4361, 2.0018, 1.4697, 38.2836, 16.018214),
}


def rows(d5, d8, d13, d19, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.8691, 5.6414, (1.48749, 70.4)),  # 1
        (-1474.9162, 1.1604, None),
        (62.1131, 1.3, (1.834, 37.3)),
        (41.3678, 7.945, (1.497, 81.6)),
        (203.4637, d5, None),  # 5
        (-126.1651, 0.8, (1.74, 31.7)),
        (33.2971, 2.3992, (1.94595, 18)),
        (125.523, d8, None),
        (145.4907, 1.6104, (1.685, 49.2)),
        (-272.5171, 0.8001, (1.6668, 33.1)),  # 10
        (27.6425, 13.3143, None),
        (42.1952, 3.3686, (1.6825, 44.4)),
        (-203.149, d13, None),
        (0.0, 0.9858, None),  # 14: stop
        (35.676, 0.8, (1.90681, 21.2)),  # 15
        (20.022, 4.6547, (1.5425, 62.9)),
        (-101.4241, 0.2, None),
        (78.8249, 1.7145, (1.6425, 58.1)),
        (-2496.6091, d19, None),
        (0.0, 0.8, (1.91082, 35.2)),  # 20
        (25.0969, 0.8692, None),
        (-289.2896, 1.1382, (1.94595, 18)),
        (-39.6656, 0.8, (1.83481, 42.7)),
        (126.0419, 1.494, None),
        (29.7525, 1.8029, (1.7859, 43.9)),  # 25
        (280.893, 2.1252, None),
        (-325.6833, 0.8001, (1.91082, 35.2)),
        (27.0613, 3.1468, (1.64769, 33.8)),
        (-21.6053, 2.8177, None),
        (-18.7808, 0.8, (1.91082, 35.2)),  # 30
        (308.3518, d31, None),
        (0.0, 3.0649, (1.94595, 18)),
        (-58.3682, d33, None),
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
