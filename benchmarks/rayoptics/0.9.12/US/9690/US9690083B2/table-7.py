"""US9690083B2/table-7: zoom lens, 14 elements, 15.45 to 43.7 mm, f/2.9 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d16, d27
    1: (15.45, 2.9, 17.5, 2.6, 9.21, 8.85, 2.584094),
    2: (26.0, 3.0, 10.2, 11.94, 6.48, 2.25, 2.580148),
    3: (43.7, 3.0, 6.0, 17.78, 1.64, 1.25, 2.582103),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.033, 1.2, (1.8081, 22.8)),  # 1
        (37.629, 5.3, (1.497, 81.6)),
        (-206.928, 4.45, None),
        (23.718, 3.9, (1.497, 81.6)),
        (128.916, d5, None),  # 5
        (-72.179, 0.9, (1.816, 46.6)),
        (26.493, 0.5, None),
        (-77.883, 1.0, (1.7725, 49.6)),
        (9.781, 2.45, (1.84666, 23.8)),
        (568.348, 0.45, None),  # 10
        (-31.22, 0.9, (1.816, 46.6)),
        (43.32, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (39.879, 2.6, (1.6968, 55.5)),
        (-9.873, 0.9, (1.85026, 32.3)),  # 15
        (-27.913, d16, None),
        (10.168, 6.55, (1.62041, 60.3)),
        (46.935, 0.75, None),
        (12.674, 3.5, (1.497, 81.6)),
        (-11.279, 1.0, (1.834, 37.2)),  # 20
        (8.211, 0.25, None),
        (10.03, 2.95, (1.83481, 42.7)),
        (-19.1, 1.1, None),
        (-8.053, 1.0, (1.7725, 49.6)),
        (-31.46, 5.08, None),  # 25
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d27, None),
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
