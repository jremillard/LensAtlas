"""US8107001B2/example-1: zoom lens, 14 elements, 41 to 147.97 mm, f/3.51 to 4.39. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d13, d19, d25, d27
    1: (41.0, 3.51, 15.925, 4.47, 29.87, 14.67, 40.53, 0.53),
    2: (81.24, 3.95, None, 27.3584, 15.21, 13.89, 51.54, 0.35),
    3: (147.97, 4.39, None, 41.64, 2.0, 15.69, 60.1, 0.36),
}


def rows(d6, d13, d19, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.115, 5.32, (1.48749, 70.23)),  # 1
        (-294.647, 0.05, None),
        (66.774, 1.8, (1.7552, 27.53)),
        (34.329, 1.5, (1.63387, 23.38)),
        (40.965, 5.3, (1.48749, 70.23)),  # 5
        (170.709, d6, None),
        (-101.271, 1.0, (1.51742, 52.43)),
        (40.517, 2.78, None),
        (-42.402, 0.79, (1.48749, 70.23)),
        (27.249, 3.05, (1.80518, 25.46)),  # 10
        (-171.5, 0.66, None),
        (-68.731, 0.92, (1.8061, 33.27)),
        (70.141, d13, None),
        (0.0, 1.5, None),  # 14: stop
        (73.699, 2.17, (1.755, 52.32)),  # 15
        (-193.105, 0.02, None),
        (36.479, 4.32, (1.51823, 58.9)),
        (-37.139, 2.0, (1.80518, 25.46)),
        (-154.4095, d19, None),
        (50.617, 3.0, (1.72342, 37.99)),  # 20
        (22.887, 2.42, None),
        (-254.02, 3.0, (1.48749, 70.44)),
        (-47.117, 0.89, None),
        (25.254, 5.56, (1.53172, 48.84)),
        (54.283, d25, None),  # 25
        (0.0, 4.57, (1.5168, 64.2)),
        (0.0, d27, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
