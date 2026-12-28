"""US9784950B2/table-16: zoom lens, 14 elements, 15.48 to 43.72 mm, f/2.9. RayOptics 0.9.12.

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
    1: (15.48, 2.9, 17.7, 2.5, 9.46, 9.49, 0.676762),
    2: (26.0, 2.9, 10.4, 12.22, 6.84, 2.4, 0.675474),
    3: (43.72, 2.9, 6.1, 18.57, 1.6, 1.28, 0.682873),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.022, 1.2, (1.8081, 22.8)),  # 1
        (33.737, 3.7, (1.497, 81.6)),
        (0.0, 4.58, None),
        (24.408, 3.3, (1.48749, 70.2)),
        (160.088, d5, None),  # 5
        (-39.224, 0.9, (1.755, 52.3)),
        (11.146, 1.28, None),
        (-23.058, 1.0, (1.72916, 54.7)),
        (-86.125, 0.1, None),
        (15.389, 2.0, (1.84666, 23.8)),  # 10
        (500.0, 0.9, (1.72916, 54.7)),
        (21.977, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (61.966, 2.4, (1.60311, 60.7)),
        (-11.543, 0.9, (1.85026, 32.3)),  # 15
        (-23.543, d16, None),
        (11.096, 2.1, (1.618, 63.4)),
        (-132.586, 0.1, None),
        (12.995, 3.26, (1.43875, 95)),
        (-19.17, 1.0, (1.744, 44.8)),  # 20
        (11.064, 3.92, None),
        (21.949, 3.99, (1.8061, 33.3)),
        (-31.758, 1.32, None),
        (-8.96, 0.95, (1.8081, 22.8)),
        (-21.977, 9.16, None),  # 25
        (0.0, 1.2, (1.51633, 64.1)),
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
