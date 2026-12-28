"""US10725272B2/example-6: zoom lens, 14 elements, 72.1 to 292 mm, f/4.69 to 6.54. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d10, d12, d25
    1: (72.1, 4.69, 11.28, 2.5, 33.481, 11.047, 38.935813),
    2: (100.0, 4.66, 8.02, 25.118, 28.557, 13.692, 38.520685),
    3: (292.0, 6.54, 2.75, 52.806, 2.155, 17.068, 65.933844),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (94.0, 5.6, (1.5168, 63.88)),  # 1
        (-475.5757, 0.2, None),
        (128.0, 1.7, (1.62004, 36.4)),
        (39.6, 8.0, (1.5168, 63.88)),
        (425.5305, d5, None),  # 5
        (-190.0, 1.3, (1.6968, 55.52)),
        (20.4656, 4.3, (1.84666, 23.8)),
        (66.5049, 2.063, None),
        (-61.8359, 1.2, (1.85026, 32.35)),
        (109.1965, d10, None),  # 10
        (128.7113, 3.3, (1.58913, 61.22)),
        (-63.7222, d12, None),
        (37.0, 5.4, (1.497, 81.73)),
        (-45.9212, 1.3, (1.85026, 32.35)),
        (148.3744, 0.2, None),  # 15
        (45.105, 3.6, (1.48749, 70.31)),
        (-172.8812, 4.0, None),
        (0.0, 26.764, None),  # 18: stop
        (-95.3704, 3.9, (1.7495, 35.25)),
        (-14.2257, 1.0, (1.6968, 55.52)),  # 20
        (24.157, 2.279, None),
        (26.2427, 4.0, (1.62004, 36.4)),
        (-55.0, 2.25, None),
        (-20.2886, 1.0, (1.84666, 23.8)),
        (-34.0, d25, None),  # 25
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
