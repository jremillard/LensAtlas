"""US8179609B2/embodiment-8: zoom lens, 20 elements, 9 to 164.7 mm, f/1.87 to 2.64. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17, d21, d38
    1: (9.0, 1.87, 31.43, 1.02, 52.53, 6.36, 10.22, 6.989564),
    2: (17.84, 1.86, 17.13, 20.37, 23.62, 10.4, 15.74, 7.003584),
    3: (164.7, 2.64, 1.91, 51.39, 5.95, 2.44, 10.36, 7.024633),
}


def rows(d7, d14, d17, d21, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (239.363, 2.2, (1.7552, 27.5)),  # 1
        (69.351, 9.58, (1.48749, 70.2)),
        (-602.651, 0.15, None),
        (72.682, 7.26, (1.603, 65.4)),
        (480.378, 0.15, None),  # 5
        (67.458, 4.92, (1.7725, 49.5)),
        (143.393, d7, None),
        (152.912, 0.75, (2.00069, 25.5)),
        (14.726, 5.69, None),
        (-53.114, 4.84, (1.92286, 18.9)),  # 10
        (-15.744, 0.7, (1.883, 40.8)),
        (75.034, 0.45, None),
        (29.992, 2.37, (1.80809, 22.8)),
        (88.684, d14, None),
        (-31.536, 0.75, (1.8044, 39.6)),  # 15
        (65.5, 2.39, (1.92286, 18.9)),
        (-1479.23, d17, None),
        (372.243, 4.34, (1.50127, 56.5)),
        (-35.011, 0.15, None),
        (326.759, 2.94, (1.51633, 64.1)),  # 20
        (-120.463, d21, None),
        (0.0, 1.5, None),  # 22: stop
        (72.445, 7.23, (1.50127, 56.5)),
        (-31.096, 1.1, (1.834, 37.2)),
        (-99.101, 35.57, None),  # 25
        (97.678, 4.97, (1.51633, 64.1)),
        (-53.578, 4.86, None),
        (-249.97, 1.2, (1.834, 37.2)),
        (21.347, 6.48, (1.56732, 42.8)),
        (-194.066, 0.5, None),  # 30
        (75.579, 6.53, (1.51633, 64.1)),
        (-25.11, 1.2, (1.834, 37.2)),
        (959.411, 0.3, None),
        (49.106, 5.58, (1.57501, 41.5)),
        (-42.099, 5.0, None),  # 35
        (0.0, 30.0, (1.60342, 38)),
        (0.0, 16.2, (1.51633, 64.2)),
        (0.0, d38, None),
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
