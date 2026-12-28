"""US11640048B2/example-3: zoom lens, 11 elements, 103 to 388.48 mm, f/5.18 to 8.24. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d7, d12, d17, d21
    1: (103.0, 5.18, 11.86, 18.23, 42.44, 32.34, 23.03, 41.1),
    2: (200.0, 6.7, 6.17, 58.18, 28.95, 18.85, 14.52, 76.59),
    3: (388.48, 8.24, 3.19, 88.23, 1.76, 16.69, 6.46, 114.0),
}


def rows(d4, d7, d12, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (91.313, 2.2, (1.8515, 40.8)),  # 1
        (59.4, 0.2, None),
        (58.75, 7.68, (1.497, 81.5)),
        (-311.05, d4, None),
        (-91.242, 1.17, (1.72916, 54.7)),  # 5
        (30.792, 2.91, (1.90366, 31.3)),
        (72.188, d7, None),
        (48.06, 5.56, (1.497, 81.5)),
        (-37.205, 1.93, None),
        (-34.091, 1.17, (1.804, 46.5)),  # 10
        (-76.576, 6.66, None),
        (0.0, d12, None),  # 12: stop
        (-483.942, 1.19, (1.90366, 31.3)),
        (39.404, 4.99, (1.51823, 58.9)),
        (-46.069, 0.21, None),  # 15
        (41.211, 3.06, (1.62004, 36.3)),
        (278.576, d17, None),
        (-83.154, 2.04, (1.84666, 23.8)),
        (-47.929, 4.2, None),
        (-47.194, 1.18, (1.59282, 68.6)),  # 20
        (36.699, d21, None),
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
