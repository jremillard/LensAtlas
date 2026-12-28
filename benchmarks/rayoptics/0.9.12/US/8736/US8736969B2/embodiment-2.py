"""US8736969B2/embodiment-2: zoom lens, 23 elements, 10 to 400 mm, f/2.2 to 3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d10, d18, d21, d25
    1: (10.0, 2.2, 28.81, 0.65, 98.29, 25.66, 0.1),
    2: (400.0, 3.8, 0.79, 91.76, 10.83, 2.1, 20.0),
}


def rows(d10, d18, d21, d25):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1060.599, 3.0, (1.83481, 42.7)),  # 1
        (159.61, 0.87, None),
        (162.914, 15.24, (1.43387, 95.1)),
        (-317.432, 6.94, None),
        (175.147, 14.72, (1.43387, 95.1)),  # 5
        (-405.326, 0.2, None),
        (132.722, 12.06, (1.43387, 95.1)),
        (1140.133, 0.2, None),
        (92.964, 11.22, (1.43387, 95.1)),
        (240.585, d10, None),  # 10
        (172.793, 1.0, (1.883, 40.8)),
        (29.358, 6.03, None),
        (-69.746, 0.9, (1.816, 46.6)),
        (45.327, 1.21, None),
        (68.856, 5.41, (1.80809, 22.8)),  # 15
        (-49.29, 0.19, None),
        (-48.523, 1.1, (1.816, 46.6)),
        (-572.2, d18, None),
        (-50.704, 1.3, (1.717, 47.9)),
        (35.266, 3.07, (1.84649, 23.9)),  # 20
        (184.392, d21, None),
        (385.895, 5.34, (1.62041, 60.3)),
        (-46.412, 0.1, None),
        (125.973, 5.38, (1.497, 81.5)),
        (-149.518, d25, None),  # 25
        (0.0, 0.1, None),  # 26: stop
        (48.263, 3.85, (1.48749, 70.2)),
        (262.06, 1.3, (1.6398, 34.5)),
        (109.441, 2.99, None),
        (39.326, 8.48, (1.48749, 70.2)),  # 30
        (-44.433, 1.5, (1.883, 40.8)),
        (35.012, 50.0, None),
        (-132.306, 3.56, (1.48749, 70.2)),
        (-35.583, 1.56, None),
        (85.061, 1.2, (1.7859, 44.2)),  # 35
        (28.578, 5.55, (1.51742, 52.4)),
        (-86.513, 0.66, None),
        (53.8, 5.21, (1.51742, 52.4)),
        (-43.661, 1.2, (1.83481, 42.7)),
        (58.426, 1.98, None),  # 40
        (98.989, 4.05, (1.48749, 70.2)),
        (-44.946, 3.8, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 8.0, None),  # 45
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
