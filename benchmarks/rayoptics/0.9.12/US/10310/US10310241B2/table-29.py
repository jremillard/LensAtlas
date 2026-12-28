"""US10310241B2/table-29: zoom lens, 15 elements, 55.959 to 291.146 mm, f/4.6 to 6.43. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d26, d28
    1: (55.959, 4.6, 14.8, 3.201, 35.478, 6.994, 14.486, 37.598548),
    2: (135.025, 5.19, 6.0, 45.662, 13.3, 11.211, 10.269, 47.08575),
    3: (291.146, 6.43, 2.8, 69.666, 2.5, 2.171, 19.309, 73.42857),
}


def rows(d5, d10, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.765, 5.94, (1.51633, 64.14)),  # 1
        (588.992, 0.15, None),
        (97.196, 1.7, (1.79952, 42.22)),
        (39.169, 8.21, (1.48749, 70.24)),
        (451.941, d5, None),  # 5
        (-172.825, 0.9, (1.72916, 54.68)),
        (22.024, 2.96, (1.84666, 23.78)),
        (44.314, 2.63, None),
        (-38.158, 0.8, (1.6968, 55.53)),
        (-136.863, d10, None),  # 10
        (85.555, 3.22, (1.72916, 54.68)),
        (-188.58, 1.64, None),
        (34.217, 4.92, (1.59522, 67.73)),
        (-56.73, 1.1, (1.8061, 33.27)),
        (136.465, 2.851, None),  # 15
        (0.0, 13.105, None),  # 16: stop
        (220.885, 1.0, (1.834, 37.34)),
        (30.589, 1.664, None),
        (60.865, 4.392, (1.497, 81.55)),
        (-53.647, 0.51, None),  # 20
        (30.636, 2.92, (1.6968, 55.53)),
        (377.447, d22, None),
        (-121.045, 2.109, (1.76182, 26.52)),
        (-42.59, 2.0, None),
        (-41.378, 0.7, (1.6968, 55.53)),  # 25
        (41.151, d26, None),
        (236.669, 2.055, (1.54072, 47.23)),
        (-380.932, d28, None),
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
