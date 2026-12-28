"""US8179609B2/embodiment-13: zoom lens, 23 elements, 10.5 to 388.15 mm, f/2 to 3.67. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d18, d21, d28, d45
    1: (10.5, 2.0, 27.65, 1.19, 132.74, 11.13, 17.52, 10.001991),
    2: (63.13, 2.0, 4.98, 92.71, 20.96, 23.55, 25.37, 10.001141),
    3: (388.15, 3.67, 0.81, 128.7, 7.58, 1.41, 24.89, 10.047738),
}


def rows(d10, d18, d21, d28, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2652.061, 3.0, (1.8061, 40.9)),  # 1
        (204.831, 1.05, None),
        (197.497, 15.28, (1.43387, 95.1)),
        (-271.18, 1.25, None),
        (208.026, 10.98, (1.43387, 95.1)),  # 5
        (-761.727, 0.2, None),
        (131.175, 8.25, (1.43387, 95.1)),
        (313.243, 0.2, None),
        (102.231, 4.95, (1.43387, 95.1)),
        (131.368, d10, None),  # 10
        (192.381, 1.5, (1.883, 40.8)),
        (21.509, 9.38, None),
        (-49.445, 1.5, (1.816, 46.6)),
        (-305.945, 0.7, None),
        (39.516, 6.67, (1.80809, 22.8)),  # 15
        (-435.042, 0.41, None),
        (248.9, 1.5, (1.816, 46.6)),
        (60.878, d18, None),
        (-51.193, 1.3, (1.717, 47.9)),
        (51.947, 2.99, (1.84649, 23.9)),  # 20
        (344.246, d21, None),
        (322.535, 5.17, (1.60738, 56.8)),
        (-71.155, 0.15, None),
        (59.01, 7.81, (1.51823, 58.9)),
        (-79.696, 0.35, None),  # 25
        (46.164, 9.05, (1.48749, 70.2)),
        (-51.986, 1.5, (1.834, 37.2)),
        (72.123, d28, None),
        (0.0, 2.0, None),  # 29: stop
        (133.53, 4.73, (1.48749, 70.2)),  # 30
        (-55.172, 1.5, (1.883, 40.8)),
        (126.627, 42.46, None),
        (-302.336, 5.0, (1.51742, 52.4)),
        (-38.361, 0.15, None),
        (537.796, 1.5, (1.7725, 49.6)),  # 35
        (110.0, 4.92, (1.51742, 52.4)),
        (-98.222, 0.4, None),
        (71.291, 7.55, (1.51742, 52.4)),
        (-34.196, 1.5, (1.883, 40.8)),
        (174.577, 0.14, None),  # 40
        (28.85, 5.44, (1.48749, 70.2)),
        (95.804, 3.8, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, d45, None),  # 45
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
