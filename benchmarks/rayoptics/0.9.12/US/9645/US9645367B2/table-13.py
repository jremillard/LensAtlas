"""US9645367B2/table-13: zoom lens, 17 elements, 153.69 to 439.5 mm, f/4.6 to 5.7. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d8, d15, d24, d31
    1: (153.69, 4.6, 7.8, 7.429, 54.983, 33.852, 22.471, 49.156874),
    2: (260.0, 5.2, 4.7, 68.732, 28.314, 25.901, 14.25, 65.327735),
    3: (439.5, 5.7, 2.8, 121.137, 11.274, 12.241, 1.6, 91.643616),
}


def rows(d5, d8, d15, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (252.584, 3.1, (1.8061, 40.9)),  # 1
        (116.42, 9.566, (1.497, 81.6)),
        (3346.979, 0.1, None),
        (156.028, 8.668, (1.497, 81.6)),
        (-1042.449, d5, None),  # 5
        (113.388, 4.558, (1.72825, 28.5)),
        (-499.442, 1.55, (1.7432, 49.3)),
        (61.92, d8, None),
        (71.297, 4.197, (1.497, 81.6)),
        (4696.152, 2.019, None),  # 10
        (-82.677, 1.5, (1.7859, 44.2)),
        (124.339, 1.0, None),
        (69.926, 3.905, (1.7495, 35.3)),
        (241.306, 4.12, None),
        (0.0, d15, None),  # 15: stop
        (156.185, 2.5, (1.76182, 26.5)),
        (72.867, 1.169, None),
        (135.095, 5.325, (1.48749, 70.2)),
        (-78.891, 0.1, None),
        (215.14, 6.978, (1.62299, 58.2)),  # 20
        (-41.25, 1.4, (1.79952, 42.2)),
        (-300.059, 0.1, None),
        (64.592, 5.335, (1.58913, 61.2)),
        (-196.277, d24, None),
        (124.996, 1.5, (1.83481, 42.7)),  # 25
        (40.795, 2.917, None),
        (1026.876, 5.521, (1.71736, 29.5)),
        (-39.392, 2.2, (1.497, 81.6)),
        (262.27, 18.075, None),
        (-45.243, 1.5, (1.816, 46.6)),  # 30
        (-130.11, d31, None),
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
