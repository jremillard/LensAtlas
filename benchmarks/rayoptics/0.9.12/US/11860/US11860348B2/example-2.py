"""US11860348B2/example-2: zoom lens, 25 elements, 206 to 485 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d10, d14, d18, d36, d40
    1: (206.0, 4.1, 6.0, 5.04, 34.12, 63.89, 1.21, 44.26),
    2: (316.09, 4.1, 3.92, 54.32, 15.61, 33.13, 3.6, 41.87),
    3: (485.0, 4.1, 2.55, 99.04, 3.02, 1.0, 1.25, 44.22),
}


def rows(d10, d14, d18, d36, d40):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1600.0, 3.0, (1.51742, 52.4)),  # 1
        (1200.0, 0.3, None),
        (210.695, 12.26, (1.43387, 95.1)),
        (-1018.987, 100.0, None),
        (-244.133, 2.4, (1.65412, 39.7)),  # 5
        (-1066.668, 0.3, None),
        (154.528, 9.69, (1.43387, 95.1)),
        (-873.781, 1.0, None),
        (96.903, 3.6, (1.6134, 44.3)),
        (80.471, d10, None),  # 10
        (230.656, 2.4, (1.497, 81.5)),
        (83.484, 5.89, None),
        (-245.992, 2.0, (1.497, 81.5)),
        (163.836, d14, None),
        (100.55, 3.76, (1.80518, 25.4)),  # 15
        (291.045, 3.44, None),
        (-172.487, 2.0, (1.59282, 68.6)),
        (257.501, d18, None),
        (86.441, 8.52, (1.43875, 94.7)),
        (-171.141, 0.2, None),  # 20
        (73.65, 4.27, (1.43875, 94.7)),
        (171.134, 26.19, None),
        (0.0, 5.65, None),  # 23: stop
        (65.272, 4.03, (1.497, 81.5)),
        (231.958, 2.67, None),  # 25
        (-98.1, 2.0, (1.804, 46.5)),
        (51.202, 3.37, None),
        (121.168, 1.8, (1.71617, 45.5)),
        (59.531, 6.63, (1.497, 81.5)),
        (-90.82, 0.15, None),  # 30
        (93.749, 3.41, (1.804, 46.5)),
        (-969.687, 3.04, None),
        (-96.382, 1.8, (1.83481, 42.7)),
        (-3738.973, 1.89, None),
        (85.232, 9.32, (1.51633, 64.1)),  # 35
        (-60.343, d36, None),
        (83.224, 1.8, (1.92286, 20.9)),
        (57.953, 4.95, None),
        (-266.633, 1.3, (1.48749, 70.2)),
        (55.76, d40, None),  # 40
        (-903.238, 2.0, (1.497, 81.5)),
        (289.6, 10.33, None),
        (133.666, 6.41, (1.56732, 42.8)),
        (-74.873, 0.15, None),
        (127.191, 3.91, (1.62004, 36.3)),  # 45
        (-252.092, 5.19, None),
        (-140.515, 2.0, (1.497, 81.5)),
        (110.305, 4.4, None),
        (-66.763, 2.0, (1.497, 81.5)),
        (-2087.402, 57.5, None),  # 50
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
