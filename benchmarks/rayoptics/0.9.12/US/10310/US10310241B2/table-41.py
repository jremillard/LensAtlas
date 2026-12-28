"""US10310241B2/table-41: zoom lens, 14 elements, 51.4 to 194.569 mm, f/4.2 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d25
    1: (51.4, 4.2, 16.4, 4.123, 30.639, 41.255262),
    2: (99.844, 5.22, 8.2, 35.391, 15.174, 59.437551),
    3: (194.569, 5.78, 4.2, 74.884, 3.057, 69.546667),
}


def rows(d5, d10, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.592, 5.865, (1.603, 65.44)),  # 1
        (7024.156, 1.966, None),
        (312.454, 1.7, (1.788, 47.37)),
        (41.001, 7.378, (1.603, 65.44)),
        (425.713, d5, None),  # 5
        (-103.502, 1.2, (1.6779, 55.34)),
        (24.583, 4.2, (1.84666, 23.78)),
        (74.776, 2.806, None),
        (-90.36, 1.5, (1.834, 37.16)),
        (114.204, d10, None),  # 10
        (0.0, 1.7, None),  # 11: stop
        (274.288, 4.056, (1.734, 51.47)),
        (-103.948, 0.1, None),
        (25.754, 6.106, (1.497, 81.55)),
        (-52.422, 1.2, (1.85026, 32.27)),  # 15
        (109.204, 15.0, None),
        (16.828, 3.6, (1.618, 63.33)),
        (25.738, 1.2, (1.58313, 59.37)),
        (17.186, 7.296, None),
        (33.718, 3.45, (1.6968, 55.53)),  # 20
        (-49.965, 4.207, None),
        (-18.238, 1.5, (1.883, 40.76)),
        (108.501, 0.2, None),
        (54.25, 2.633, (1.74, 28.3)),
        (-118.278, d25, None),  # 25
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
