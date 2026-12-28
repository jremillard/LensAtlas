"""US9784950B2/table-4: zoom lens, 14 elements, 15.51 to 44.28 mm, f/2.9. RayOptics 0.9.12.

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
    1: (15.51, 2.9, 17.6, 1.65, 9.66, 10.48, 0.559528),
    2: (21.53, 2.9, 12.5, 9.04, 8.0, 4.76, 0.547569),
    3: (44.28, 2.9, 6.0, 18.89, 1.67, 1.24, 0.510203),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.47, 1.2, (1.8081, 22.8)),  # 1
        (31.462, 4.3, (1.497, 81.6)),
        (-1288.781, 4.8, None),
        (31.049, 3.3, (1.48749, 70.2)),
        (300.0, d5, None),  # 5
        (-271.357, 1.0, (1.72916, 54.7)),
        (24.869, 1.0, None),
        (-24.895, 1.0, (1.72916, 54.7)),
        (14.025, 1.0, None),
        (13.811, 2.3, (1.84666, 23.8)),  # 10
        (106.194, 1.0, (1.7725, 49.6)),
        (20.845, d12, None),
        (0.0, 0.9, None),  # 13: stop
        (61.019, 2.6, (1.6968, 55.5)),
        (-10.237, 1.0, (1.85026, 32.3)),  # 15
        (-23.289, d16, None),
        (19.488, 2.2, (1.6968, 55.5)),
        (90.0, 0.3, None),
        (9.058, 3.0, (1.497, 81.6)),
        (77.335, 1.0, (1.72342, 38)),  # 20
        (8.914, 5.2, None),
        (20.839, 2.3, (1.603, 65.5)),
        (-31.652, 2.5, None),
        (-9.926, 1.0, (1.56732, 42.8)),
        (-16.919, 9.28, None),  # 25
        (0.0, 1.05, (1.51633, 64.1)),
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
