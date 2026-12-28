"""US12222478B2/example-5: zoom lens, 22 elements, 71.4 to 196 mm, f/2.87 to 2.86. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d25, d30, d41
    1: (71.4, 2.865, 16.833, 2.882, 50.3, 17.27, 2.0, 53.81859),
    2: (140.0, 2.937, 8.547, 35.671, 17.511, 14.466, 4.804, 53.818729),
    3: (196.0, 2.862, 6.099, 50.879, 2.303, 17.27, 2.0, 53.82005),
}


def rows(d5, d13, d25, d30, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (120.9968, 2.8, (1.95, 29.37)),  # 1
        (87.1284, 9.9, (1.49782, 82.57)),
        (-1437.7034, 0.1, None),
        (97.3639, 7.7, (1.456, 91.37)),
        (657.2584, d5, None),  # 5
        (73.3211, 2.4, (1.68348, 54.8)),
        (33.4326, 10.25, None),
        (-134.276, 2.0, (1.62731, 59.3)),
        (104.3177, 2.0, None),
        (55.9364, 4.4, (1.84666, 23.78)),  # 10
        (193.3567, 3.55, None),
        (-72.8793, 2.2, (1.62731, 59.3)),
        (610.0253, d13, None),
        (0.0, 2.5, None),  # 14: stop
        (667.5061, 3.7, (1.83481, 42.73)),  # 15
        (-127.3487, 0.2, None),
        (91.7403, 3.85, (1.59319, 67.9)),
        (0.0, 0.2, None),
        (52.702, 4.9, (1.49782, 82.57)),
        (340.983, 2.12, None),  # 20
        (-123.5481, 2.2, (2.001, 29.13)),
        (172.9724, 4.55, None),
        (104.9767, 5.75, (1.90265, 35.72)),
        (-70.9523, 2.2, (1.58144, 40.98)),
        (42.9618, d25, None),  # 25
        (69.6971, 4.8, (1.49782, 82.57)),
        (-171.2975, 0.1, None),
        (43.3301, 2.0, (1.95, 29.37)),
        (28.6216, 5.55, (1.59319, 67.9)),
        (175.1153, d30, None),  # 30
        (59.1962, 1.8, (1.804, 46.6)),
        (33.4254, 5.15, None),
        (127.3817, 3.35, (1.84666, 23.78)),
        (-127.3822, 1.6, (1.68348, 54.8)),
        (43.0982, 2.539, None),  # 35
        (0.0, 1.6, (1.95375, 32.32)),
        (71.1938, 3.75, None),
        (107.032, 3.85, (1.59319, 67.9)),
        (-166.0515, 0.15, None),
        (49.837, 3.9, (1.71999, 50.27)),  # 40
        (161.1123, d41, None),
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
