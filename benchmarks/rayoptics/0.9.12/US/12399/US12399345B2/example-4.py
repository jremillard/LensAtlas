"""US12399345B2/example-4: zoom lens, 30 elements, 143.99 to 411 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d5, d14, d32, d35
    1: (143.99, 4.1, 8.54, 2.5, 93.24, 2.46, 22.56),
    2: (268.68, 4.1, 4.6, 59.47, 36.27, 6.3, 18.73),
    3: (411.0, 4.1, 3.01, 94.39, 1.35, 2.0, 23.03),
}


def rows(d5, d14, d32, d35):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (348.214, 4.0, (1.673, 38.3)),  # 1
        (155.532, 14.01, (1.43875, 94.7)),
        (-713.399, 0.3, None),
        (159.388, 11.0, (1.43875, 94.7)),
        (6056.224, d5, None),  # 5
        (85.693, 9.59, (1.65412, 39.7)),
        (-482.32, 0.3, None),
        (1229.057, 1.8, (1.60342, 38)),
        (47.388, 10.0, None),
        (-280.812, 1.8, (1.497, 81.5)),  # 10
        (51.38, 7.13, (1.91082, 35.3)),
        (194.966, 5.57, None),
        (-82.611, 1.8, (1.72916, 54.7)),
        (293.893, d14, None),
        (196.9, 6.61, (1.497, 81.5)),  # 15
        (-114.138, 0.3, None),
        (93.409, 4.07, (1.497, 81.5)),
        (252.342, 0.3, None),
        (63.068, 3.87, (1.497, 81.5)),
        (103.727, 6.11, None),  # 20
        (-93.47, 2.2, (1.48749, 70.2)),
        (71.054, 5.98, None),
        (0.0, 12.58, None),  # 23: stop
        (92.191, 8.7, (1.59522, 67.7)),
        (-96.989, 0.81, None),  # 25
        (-314.351, 2.0, (1.6134, 44.3)),
        (67.755, 5.0, None),
        (135.609, 1.8, (1.85478, 24.8)),
        (55.827, 7.22, (1.59282, 68.6)),
        (-345.354, 0.15, None),  # 30
        (76.673, 4.86, (1.8707, 40.7)),
        (5031.14, d32, None),
        (-10122.483, 3.34, (1.89286, 20.4)),
        (-122.717, 1.5, (1.673, 38.1)),
        (59.654, d35, None),  # 35
        (25.645, 6.36, (1.59282, 68.6)),
        (155.139, 0.2, None),
        (50.156, 1.2, (1.7725, 49.6)),
        (18.293, 7.19, (1.6668, 33)),
        (1574.067, 1.2, (2.001, 29.1)),  # 40
        (32.73, 4.66, None),
        (149.83, 1.1, (2.001, 29.1)),
        (16.142, 12.22, (1.72047, 34.7)),
        (-16.651, 1.0, (1.76385, 48.5)),
        (42.035, 1.0, None),  # 45
        (34.733, 9.67, (1.59551, 39.2)),
        (-21.544, 1.2, (1.76385, 48.5)),
        (-545.234, 3.0, None),
        (67.735, 8.22, (1.6398, 34.5)),
        (-127.121, 3.04, None),  # 50
        (-141.175, 2.0, (2.001, 29.1)),
        (191.628, 41.27, None),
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
