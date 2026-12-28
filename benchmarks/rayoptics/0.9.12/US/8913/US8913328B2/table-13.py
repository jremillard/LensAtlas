"""US8913328B2/table-13: zoom lens, 17 elements, 70.21 to 198.32 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d8, d15, d21, d36
    1: (70.21, 2.9, 17.8, 22.46, 3.43, 32.85, 53.02, 2.48817),
    2: (118.15, 3.0, 10.4, 17.2, 58.65, 21.4, 14.51, 2.488066),
    3: (198.32, 2.9, 6.1, 23.42, 84.1, 1.28, 2.96, 2.479947),
}


def rows(d6, d8, d15, d21, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1078.793, 3.64, (1.6727, 32.2)),  # 1
        (228.294, 1.82, None),
        (318.254, 15.02, (1.497, 81.6)),
        (-283.104, 0.45, None),
        (160.24, 9.97, (1.48749, 70.4)),  # 5
        (402.704, d6, None),
        (121.556, 14.61, (1.497, 81.6)),
        (1644.39, d8, None),
        (-332.485, 3.18, (1.8042, 46.5)),
        (92.022, 3.79, None),  # 10
        (-115.625, 3.18, (1.618, 63.4)),
        (49.051, 7.68, (1.84666, 23.8)),
        (-769.319, 1.7, None),
        (-162.801, 3.18, (1.834, 37.3)),
        (134.984, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (-900.404, 5.32, (1.72916, 54.7)),
        (-101.728, 0.23, None),
        (93.925, 8.62, (1.497, 81.6)),
        (-80.655, 2.28, (1.84666, 23.8)),  # 20
        (-185.427, d21, None),
        (58.914, 4.7, (1.72916, 54.7)),
        (117.106, 0.23, None),
        (29.271, 11.83, (1.497, 81.6)),
        (105.898, 4.09, (1.58267, 46.6)),  # 25
        (22.521, 17.32, None),
        (102.961, 6.63, (1.6968, 55.5)),
        (-77.29, 3.1, None),
        (-41.651, 2.05, (1.744, 44.9)),
        (87.545, 0.23, None),  # 30
        (49.088, 9.35, (1.48749, 70.4)),
        (-93.64, 22.75, None),
        (0.0, 2.5, (1.51633, 64.1)),
        (0.0, 9.19, None),
        (0.0, 2.27, (1.51633, 64.1)),  # 35
        (0.0, d36, None),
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
