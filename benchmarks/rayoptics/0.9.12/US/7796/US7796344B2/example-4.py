"""US7796344B2/example-4: zoom lens, 13 elements, 41.211 to 193.733 mm, f/3.73 to 7.18. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d21, d23
    1: (41.211, 3.73123, 16.2431, 4.0, 29.1704, 9.5265, 26.3617, 3.0),
    2: (89.3336, 4.26565, None, 37.0408, 12.4, 9.5266, 17.1321, 12.5469),
    3: (193.7326, 7.17771, None, 46.5472, 1.4999, 9.5269, 1.6, 56.8386),
}


def rows(d5, d11, d17, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (79.5908, 1.5, (1.878, 38.2)),  # 1
        (46.5943, 5.4597, (1.497, 81.6)),
        (155.0195, 0.1936, None),
        (43.4463, 6.1136, (1.497, 81.6)),
        (211.4501, d5, None),  # 5
        (-64.0596, 0.9, (1.7567, 36.3)),
        (22.895, 2.8977, (1.82114, 24.1)),
        (249.9292, 1.0, None),
        (-340.8329, 1.1337, (1.7567, 36.3)),
        (25.3254, 2.1077, (1.84666, 23.8)),  # 10
        (68.8291, d11, None),
        (0.0, 1.4, None),  # 12: stop
        (2150.0734, 1.4435, (1.5938, 61.4)),
        (-69.2945, 0.101, None),
        (48.2019, 2.2998, (1.5254, 70.5)),  # 15
        (-30.6398, 0.75, (1.83918, 23.9)),
        (-94.6695, d17, None),
        (234.4311, 1.5758, (1.497, 81.6)),
        (-113.3795, 10.2084, None),
        (117.935, 1.742, (1.71852, 33.5)),  # 20
        (-186.9762, d21, None),
        (-49.7205, 0.7743, (1.497, 81.4)),
        (35.465, d23, None),
        (0.0, 4.1999, (1.5168, 64.2)),
        (0.0, 0.968, None),  # 25
        (0.0, 0.0, None),
        (0.0, 0.05779, None),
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
