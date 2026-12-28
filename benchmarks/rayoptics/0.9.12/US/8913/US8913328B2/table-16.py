"""US8913328B2/table-16: zoom lens, 16 elements, 15.41 to 43.65 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d7, d12, d18, d33
    1: (15.41, 2.9, 17.6, 6.22, 1.12, 10.53, 7.23, 0.5372),
    2: (26.0, 2.9, 10.2, 4.42, 12.64, 7.11, 1.0, 0.531425),
    3: (43.65, 2.9, 6.0, 4.06, 18.57, 1.5, 1.05, 0.527114),
}


def rows(d5, d7, d12, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-61.575, 1.0, (1.6398, 34.6)),  # 1
        (68.594, 4.59, (1.43875, 95)),
        (-48.112, 0.1, None),
        (49.828, 3.12, (1.48749, 70.4)),
        (-254.458, d5, None),  # 5
        (28.028, 3.12, (1.497, 81.6)),
        (184.038, d7, None),
        (-88.25, 1.0, (1.83481, 42.7)),
        (6.39, 2.0, (1.84666, 23.8)),
        (20.873, 0.88, None),  # 10
        (-19.969, 0.8, (1.72916, 54.7)),
        (188.406, d12, None),
        (-111.911, 1.4, (1.72916, 54.7)),
        (-29.189, 0.1, None),
        (26.449, 2.47, (1.48749, 70.4)),  # 15
        (-15.427, 0.8, (1.84666, 23.8)),
        (-31.044, 0.24, None),
        (0.0, d18, None),  # 18: stop
        (14.211, 1.41, (1.497, 81.6)),
        (96.066, 0.12, None),  # 20
        (6.943, 2.31, (1.618, 63.4)),
        (35.507, 0.9, (1.54814, 45.8)),
        (5.015, 4.27, None),
        (26.408, 1.64, (1.66446, 35.8)),
        (-19.641, 0.72, None),  # 25
        (-9.068, 0.8, (1.72342, 38)),
        (14.824, 0.15, None),
        (11.075, 2.26, (1.48749, 70.4)),
        (-20.783, 5.03, None),
        (0.0, 0.55, (1.51633, 64.1)),  # 30
        (0.0, 2.02, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d33, None),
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
