"""US12399345B2/example-6: zoom lens, 32 elements, 144.48 to 411 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d32, d35
    1: (144.48, 4.1, 8.52, 2.0, 95.2, 8.15, 3.0, 24.09),
    2: (269.4, 4.1, 4.59, 59.04, 36.92, 9.39, 6.63, 20.46),
    3: (411.0, 4.1, 3.01, 94.0, 1.2, 10.15, 3.0, 24.09),
}


def rows(d5, d14, d22, d32, d35):
    """Surfaces 1 to 56: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (337.251, 3.5, (1.72047, 34.7)),  # 1
        (158.275, 13.75, (1.497, 81.5)),
        (-1027.574, 0.3, None),
        (163.884, 11.3, (1.43875, 94.7)),
        (7458.212, d5, None),  # 5
        (323.613, 5.43, (1.6727, 32.1)),
        (-255.837, 6.16, None),
        (-195.213, 1.8, (1.51742, 52.4)),
        (57.043, 7.51, None),
        (-472.171, 1.8, (1.497, 81.5)),  # 10
        (60.524, 6.58, (1.883, 40.8)),
        (228.247, 5.21, None),
        (-97.594, 1.8, (1.755, 52.3)),
        (-557.632, d14, None),
        (150.469, 5.98, (1.497, 81.5)),  # 15
        (-278.413, 0.3, None),
        (93.334, 5.65, (1.497, 81.5)),
        (843.516, 0.3, None),
        (63.911, 5.81, (1.497, 81.5)),
        (132.786, 9.28, None),  # 20
        (-168.942, 2.2, (1.53172, 48.8)),
        (52.656, d22, None),
        (0.0, 0.95, None),  # 23: stop
        (58.788, 9.1, (1.59522, 67.7)),
        (-154.429, 0.86, None),  # 25
        (278.909, 2.0, (1.738, 32.3)),
        (48.964, 5.05, None),
        (162.568, 1.8, (1.72047, 34.7)),
        (76.835, 5.38, (1.59282, 68.6)),
        (-457.24, 0.15, None),  # 30
        (64.282, 4.7, (1.883, 40.8)),
        (348.254, d32, None),
        (-448.66, 3.65, (2.00069, 25.5)),
        (-82.017, 1.5, (1.76385, 48.5)),
        (59.367, d35, None),  # 35
        (25.121, 6.63, (1.59282, 68.6)),
        (340.091, 0.2, None),
        (72.638, 1.2, (1.72916, 54.7)),
        (24.635, 6.32, (1.76182, 26.5)),
        (-223.259, 1.2, (2.0509, 26.9)),  # 40
        (29.346, 5.98, None),
        (131.476, 1.1, (2.0509, 26.9)),
        (16.89, 11.78, (1.72047, 34.7)),
        (-14.662, 1.0, (1.76385, 48.5)),
        (69.41, 1.0, None),  # 45
        (36.31, 8.87, (1.59551, 39.2)),
        (-21.335, 1.2, (1.76385, 48.5)),
        (609.16, 12.0, None),
        (61.553, 7.13, (1.497, 81.5)),
        (834.029, 0.3, None),  # 50
        (64.536, 2.0, (1.7725, 49.6)),
        (38.148, 0.7, None),
        (39.655, 11.97, (1.60342, 38)),
        (-175.599, 0.2, None),
        (-198.622, 2.0, (1.71736, 29.5)),  # 55
        (63.81, 25.0, None),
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
