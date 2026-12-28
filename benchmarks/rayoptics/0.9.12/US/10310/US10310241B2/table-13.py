"""US10310241B2/table-13: zoom lens, 15 elements, 123.7 to 290.532 mm, f/4.6 to 6.03. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d27
    1: (123.7, 4.6, 6.5, 8.87, 18.93, 27.91, 37.600536),
    2: (199.066, 5.1, 4.0, 51.24, 7.36, 13.25, 59.675183),
    3: (290.532, 6.03, 2.8, 68.92, 6.82, 2.5, 90.719435),
}


def rows(d5, d15, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.162, 6.719, (1.48749, 70.24)),  # 1
        (1062.964, 0.15, None),
        (72.242, 1.7, (1.79952, 42.22)),
        (40.808, 7.95, (1.497, 81.55)),
        (95.931, d5, None),  # 5
        (-99.283, 1.1, (1.65412, 39.68)),
        (46.676, 3.671, (1.84666, 23.78)),
        (-227.495, 1.85, None),
        (-45.478, 1.1, (1.744, 44.79)),
        (-130.368, 4.24, None),  # 10
        (1010.844, 3.02, (1.6968, 55.53)),
        (-57.629, 0.2, None),
        (47.198, 4.388, (1.58913, 61.13)),
        (-554.056, 1.12, (1.90366, 31.31)),
        (39.442, d15, None),  # 15
        (0.0, 9.97, None),  # 16: stop
        (1476.75, 2.844, (1.497, 81.55)),
        (-113.772, 1.0, None),
        (2490.306, 5.6, (1.58913, 61.13)),
        (-27.109, 1.0, (1.7495, 35.33)),  # 20
        (-601.561, 0.5, None),
        (149.878, 3.977, (1.8044, 39.58)),
        (-66.211, d23, None),
        (-65.9, 1.84, (1.80518, 25.43)),
        (-34.671, 1.16, None),  # 25
        (-33.551, 0.8, (1.618, 63.33)),
        (52.978, d27, None),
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
