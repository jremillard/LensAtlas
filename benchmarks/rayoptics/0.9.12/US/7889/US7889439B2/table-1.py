"""US7889439B2/table-1: zoom lens, 14 elements, 30 to 107.09 mm, f/4.14 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d25, d31
    1: (30.0001, 4.14, 15.945, 1.9728, 9.7735, 16.6581, 0.500721),
    2: (65.5002, 4.85, 7.12, 19.9502, 5.1106, 22.6196, 0.498556),
    3: (107.0904, 5.75, 4.395, 25.5252, 1.6047, 30.2744, 0.493428),
}


def rows(d5, d12, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (280.8182, 0.95, (1.834, 37.16)),  # 1
        (51.9013, 3.0, (1.49782, 82.52)),
        (-69.7458, 4.2, None),
        (39.2708, 2.35, (1.49782, 82.52)),
        (-1873.4179, d5, None),  # 5
        (-150.2667, 0.8, (1.6968, 55.53)),
        (30.0997, 0.85, None),
        (-29.0467, 0.8, (1.6968, 55.53)),
        (18.3923, 2.2, (1.84666, 23.78)),
        (-166.9992, 1.0, None),  # 10
        (-20.5558, 0.8, (1.72916, 54.68)),
        (4007.8031, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (75.9842, 2.15, (1.60311, 60.64)),
        (-23.7528, 0.1, None),  # 15
        (20.7865, 3.3, (1.49782, 82.52)),
        (-15.5285, 0.8, (1.80384, 33.89)),
        (77.118, 0.1, None),
        (13.9597, 2.7, (1.603, 65.44)),
        (-83.0727, 8.55, None),  # 20
        (-29.0384, 0.8, (1.744, 44.79)),
        (6.7551, 3.75, (1.61293, 37)),
        (-16.0409, 0.85, None),
        (-8.2498, 1.15, (1.788, 47.37)),
        (-13.8878, d25, None),  # 25
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),  # 30
        (0.0, d31, None),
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
