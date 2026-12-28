"""US9509912B2/embodiment-6: zoom lens, 15 elements, 71.98 to 289.94 mm, f/4.16 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d22, d26, d28
    1: (71.98, 4.16, 10.75, 2.29, 13.24, 18.44, 4.15, 19.44, 42.84),
    2: (132.96, 5.81, 5.87, 39.13, 9.03, -7.81, 2.62, 20.98, 73.31),
    3: (289.94, 5.88, 2.7, 80.19, 1.45, 7.7, 3.11, 20.49, 65.38),
}


def rows(d5, d10, d16, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.372, 4.94, (1.87394, 33.2)),  # 1
        (116.578, 0.15, None),
        (81.662, 1.7, (1.86471, 31.2)),
        (35.777, 8.02, (1.497, 81.5)),
        (151.352, d5, None),  # 5
        (-62.903, 0.9, (1.84659, 38.2)),
        (22.19, 2.88, (1.92286, 18.9)),
        (96.712, 1.86, None),
        (-33.489, 0.8, (1.83258, 42.2)),
        (0.0, d10, None),  # 10
        (333.03, 3.85, (1.804, 46.6)),
        (-34.574, -0.02, None),
        (46.736, 5.65, (1.497, 81.5)),
        (-33.218, 1.1, (1.90366, 31.3)),
        (-358.332, 2.11, None),  # 15
        (0.0, d16, None),  # 16: stop
        (101.897, 2.0, (1.8061, 33.3)),
        (32.992, 0.74, None),
        (56.958, 3.28, (1.72916, 54.7)),
        (-90.295, 0.1, None),  # 20
        (23.551, 4.55, (1.48429, 78.7)),
        (-754.746, d22, None),
        (-160.298, 1.67, (1.50885, 53)),
        (-43.608, 3.51, None),
        (-46.619, 0.7, (1.73567, 57.4)),  # 25
        (23.843, d26, None),
        (-36.498, 2.86, (1.76161, 27.2)),
        (-26.197, d28, None),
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
