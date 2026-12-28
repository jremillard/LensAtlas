"""US9253382B2/example-3: zoom lens, 15 elements, 56.8 to 241.32 mm, f/4.16 to 5.88. RayOptics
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
    1: (56.8, 4.16, 13.52, 5.87, 24.92, 19.96, 4.1, 11.86, 38.57),
    2: (135.16, 5.18, 5.77, 43.27, 11.82, 13.68, 3.4, 12.56, 57.95),
    3: (241.32, 5.88, 3.24, 60.87, 1.5, 16.56, 2.05, 13.91, 65.38),
}


def rows(d5, d10, d16, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.708, 4.54, (1.48749, 70.2)),  # 1
        (0.0, 0.15, None),
        (96.801, 1.7, (1.65412, 39.7)),
        (38.081, 6.35, (1.48749, 70.2)),
        (328.523, d5, None),  # 5
        (-184.565, 0.8, (1.713, 53.9)),
        (19.233, 2.61, (1.80809, 22.8)),
        (43.17, 2.06, None),
        (-40.963, 0.8, (1.804, 46.6)),
        (66857.597, d10, None),  # 10
        (156.448, 2.88, (1.804, 46.6)),
        (-53.274, 2.84, None),
        (30.717, 5.21, (1.497, 81.5)),
        (-48.144, 1.12, (1.90366, 31.3)),
        (127.403, 2.65, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-85.617, 1.0, (1.8061, 33.3)),
        (39.709, 0.36, None),
        (57.007, 3.21, (1.72916, 54.7)),
        (-41.442, 0.1, None),  # 20
        (28.396, 3.21, (1.65844, 50.9)),
        (267.012, d22, None),
        (-115.808, 1.56, (1.76182, 26.5)),
        (-39.33, 2.16, None),
        (-39.123, 0.7, (1.6968, 55.5)),  # 25
        (28.866, d26, None),
        (46.017, 2.6, (1.54072, 47.2)),
        (131.738, d28, None),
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
