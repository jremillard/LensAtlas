"""US11520126B2/example-9: zoom lens, 19 elements, 87.426 to 165.27 mm, f/2.49 to 2.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d18, d39, d45
    1: (87.4258, 2.48584, 11.3587, 2.0, 48.3953, 16.5091, 0.411965),
    2: (120.1787, 2.49939, None, 21.1127, 22.9172, 22.8744, -0.149209),
    3: (165.2702, 2.50123, None, 41.285, 2.0, 23.6194, -1.196829),
}


def rows(d8, d18, d39, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (162.1425, 10.0234, (1.497, 81.6)),  # 1
        (-263.0639, 0.2, None),
        (302.1001, 3.7377, (1.72916, 54.7)),
        (975.4174, 3.3406, None),
        (-326.7942, 3.0, (1.5927, 35.4)),  # 5
        (86.8398, 0.8486, None),
        (89.786, 7.4898, (1.8042, 46.5)),
        (386.6735, d8, None),
        (133.7793, 4.9217, (1.738, 32.3)),
        (7926.0056, 8.2588, None),  # 10
        (267.7651, 2.0, (1.5168, 64.2)),
        (73.7733, 4.4115, None),
        (-154.9122, 2.0, (1.5168, 64.2)),
        (51.8333, 6.4582, None),
        (-68.8048, 2.0, (1.5168, 64.2)),  # 15
        (308.0358, 9.8438, None),
        (136.4113, 3.9202, (1.5927, 35.4)),
        (0.0, d18, None),
        (0.0, 17.5425, None),  # 19: stop
        (185.0889, 7.4513, (1.497, 81.6)),  # 20
        (-94.3087, 1.7236, None),
        (-69.9549, 2.2, (1.673, 38.3)),
        (-142.0263, 4.3518, None),
        (81.8745, 7.408, (1.5927, 35.4)),
        (-469.3507, 6.5141, None),  # 25
        (-203.2278, 2.2, (1.673, 38.3)),
        (86.7912, 0.9116, None),
        (98.1618, 9.7425, (1.4586, 90.2)),
        (-87.2016, 32.7003, None),
        (55.1161, 2.2, (1.738, 32.3)),  # 30
        (50.439, 13.2363, None),
        (-50.2682, 2.2, (1.58144, 40.7)),
        (160.3233, 3.4755, None),
        (-512.4664, 5.0397, (1.738, 32.3)),
        (-109.0424, 0.2, None),  # 35
        (165.0072, 9.7815, (1.4586, 90.2)),
        (-92.3468, 0.2, None),
        (90.2342, 8.5335, (1.4586, 90.2)),
        (-483.456, d39, None),
        (0.0, 91.0, (1.5168, 64.2)),  # 40
        (0.0, 1.0, None),
        (0.0, 1.0, (1.47401, 65.4)),
        (0.0, 1.0, None),
        (0.0, 3.0, (1.50847, 61.2)),
        (0.0, d45, None),  # 45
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
