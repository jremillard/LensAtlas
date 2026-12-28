"""US8179609B2/embodiment-12: zoom lens, 21 elements, 8 to 127.35 mm, f/1.9 to 2.05. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d10, d17, d20, d22, d41
    1: (8.0, 1.9, 34.51, 0.56, 54.09, 13.45, 13.95, 6.998652),
    2: (10.25, 1.89, 28.23, 6.73, 35.2, 16.34, 23.78, 6.986352),
    3: (127.35, 2.05, 2.47, 46.73, 7.88, 8.51, 18.93, 6.965237),
}


def rows(d10, d17, d20, d22, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-163.326, 2.3, (1.7552, 27.5)),  # 1
        (135.188, 8.1, None),
        (354.309, 11.41, (1.43875, 94.9)),
        (-133.684, 0.4, None),
        (253.11, 8.8, (1.43387, 95.1)),  # 5
        (-193.587, 10.02, None),
        (118.587, 10.94, (1.5924, 68.3)),
        (-228.593, 0.15, None),
        (54.147, 6.27, (1.755, 52.3)),
        (91.651, d10, None),  # 10
        (48.328, 1.0, (1.883, 40.8)),
        (14.954, 8.78, None),
        (-60.438, 7.62, (1.80809, 22.8)),
        (-13.587, 0.75, (1.883, 40.8)),
        (70.376, 0.18, None),  # 15
        (27.454, 2.37, (1.6668, 33)),
        (53.13, d17, None),
        (-48.773, 0.75, (1.7432, 49.3)),
        (41.859, 2.5, (1.84649, 23.9)),
        (150.75, d20, None),  # 20
        (101.812, 4.01, (1.7725, 49.6)),
        (-84.362, d22, None),
        (0.0, 1.5, None),  # 23: stop
        (76.376, 3.97, (1.53172, 48.8)),
        (-184.227, 0.4, None),  # 25
        (137.843, 6.39, (1.48749, 70.2)),
        (-33.92, 1.0, (1.883, 40.8)),
        (-179.819, 36.0, None),
        (-776.735, 4.19, (1.48749, 70.2)),
        (-37.38, 4.83, None),  # 30
        (-88.291, 1.0, (1.83489, 42.6)),
        (20.098, 8.24, (1.48749, 70.2)),
        (-61.065, 0.15, None),
        (51.078, 6.5, (1.497, 81.5)),
        (-29.677, 1.0, (1.883, 40.8)),  # 35
        (-51610.863, 0.29, None),
        (43.139, 6.1, (1.57501, 41.5)),
        (-40.441, 4.5, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),  # 40
        (0.0, d41, None),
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
