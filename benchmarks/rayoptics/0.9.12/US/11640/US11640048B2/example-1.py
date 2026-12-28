"""US11640048B2/example-1: zoom lens, 14 elements, 103 to 388.5 mm, f/5 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d14, d19, d21, d24
    1: (103.0, 5.0, 11.86, 5.5, 26.2, 56.54, 29.72, 9.63, 38.4),
    2: (200.0, 6.26, 6.17, 57.13, 14.37, 36.33, 18.99, 20.36, 58.61),
    3: (388.5, 7.1, 3.19, 106.68, 3.01, 16.93, 2.0, 37.35, 78.01),
}


def rows(d5, d8, d14, d19, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (111.282, 4.89, (1.48749, 70.2)),  # 1
        (4709.206, 0.2, None),
        (134.167, 2.5, (1.7432, 49.3)),
        (61.569, 6.64, (1.497, 81.5)),
        (403.791, d5, None),  # 5
        (-126.378, 1.3, (1.804, 46.5)),
        (29.248, 3.36, (2.001, 29.1)),
        (61.656, d8, None),
        (380.145, 2.24, (1.8919, 37.1)),
        (38.497, 4.2, (1.59282, 68.6)),  # 10
        (-145.198, 0.2, None),
        (51.967, 2.62, (1.72825, 28.5)),
        (203.62, 2.39, None),
        (0.0, d14, None),  # 14: stop
        (1813.855, 1.3, (2.001, 29.1)),  # 15
        (56.675, 4.92, (1.48749, 70.2)),
        (-62.454, 0.2, None),
        (62.951, 3.71, (1.734, 51.5)),
        (-210.367, d19, None),
        (357.436, 1.3, (1.497, 81.5)),  # 20
        (42.882, d21, None),
        (246.554, 6.0, (1.80809, 22.8)),
        (-84.837, 1.63, (1.713, 53.9)),
        (56.3, d24, None),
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
