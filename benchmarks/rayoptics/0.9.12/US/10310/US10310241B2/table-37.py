"""US10310241B2/table-37: zoom lens, 14 elements, 51.601 to 242.76 mm, f/4.3 to 6.47. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d25
    1: (51.601, 4.3, 16.3, 4.8, 32.263, 42.352111),
    2: (100.118, 5.25, 8.2, 36.184, 19.735, 58.423643),
    3: (242.76, 6.47, 3.4, 69.535, 3.7, 78.816594),
}


def rows(d5, d10, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (73.372, 4.737, (1.64, 60.08)),  # 1
        (308.552, 0.15, None),
        (98.116, 1.7, (1.834, 37.16)),
        (45.864, 6.874, (1.48749, 70.24)),
        (320.457, d5, None),  # 5
        (-543.0, 1.2, (1.6968, 55.53)),
        (20.527, 4.2, (1.84666, 23.78)),
        (50.126, 2.806, None),
        (-56.691, 1.5, (1.83481, 42.72)),
        (113.676, d10, None),  # 10
        (66.417, 3.581, (1.7725, 49.6)),
        (-89.59, 2.0, None),
        (26.536, 5.796, (1.497, 81.55)),
        (-33.059, 1.2, (1.85026, 32.27)),
        (55.548, 1.675, None),  # 15
        (0.0, 7.268, None),  # 16: stop
        (125.175, 2.873, (1.62299, 58.17)),
        (-26.979, 1.2, (1.6668, 33.05)),
        (61.108, 5.654, None),
        (97.439, 3.45, (1.80518, 25.43)),  # 20
        (-37.663, 16.06, None),
        (-22.183, 1.5, (1.91082, 35.25)),
        (-96.715, 0.2, None),
        (58.834, 2.633, (1.6968, 55.53)),
        (-310.598, d25, None),  # 25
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
