"""US9690083B2/table-1: zoom lens, 14 elements, 15.45 to 44.1 mm, f/2.8 to 2.9. RayOptics 0.9.12.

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
    1: (15.45, 2.8, 17.5, 2.5, 8.85, 4.7, 2.711804),
    2: (26.0, 2.9, 10.2, 8.47, 6.23, 1.35, 2.710486),
    3: (44.1, 2.9, 5.9, 12.21, 1.48, 2.36, 2.712427),
}


def rows(d5, d12, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.668, 1.2, (1.8081, 22.8)),  # 1
        (22.349, 5.0, (1.497, 81.6)),
        (918.122, 3.54, None),
        (21.783, 3.85, (1.497, 81.6)),
        (205.847, d5, None),  # 5
        (-252.348, 0.9, (1.816, 46.6)),
        (13.19, 0.75, None),
        (215.787, 1.0, (1.7725, 49.6)),
        (7.859, 2.45, (1.84666, 23.8)),
        (119.798, 0.9, None),  # 10
        (-15.177, 0.9, (1.816, 46.6)),
        (268.441, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (41.749, 2.6, (1.62041, 60.3)),
        (-8.616, 0.9, (1.85026, 32.3)),  # 15
        (-18.303, d16, None),
        (11.173, 2.1, (1.618, 63.4)),
        (20.035, 1.1, None),
        (9.392, 3.3, (1.43875, 95)),
        (49.987, 1.0, (1.801, 35)),  # 20
        (8.185, 0.5, None),
        (13.28, 2.75, (1.834, 37.2)),
        (-22.894, 1.85, None),
        (-9.118, 1.0, (1.74077, 27.8)),
        (-21.41, 8.65, None),  # 25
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
