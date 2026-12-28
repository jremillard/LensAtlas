"""US10338360B2/table-4: zoom lens, 14 elements, 56.498 to 289.884 mm, f/4.5 to 6.27. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d22, d26
    1: (56.498, 4.5, 14.5, 13.914, 34.066, 3.01, 51.990243),
    2: (99.947, 4.79, 8.0, 50.109, 19.088, 6.188, 52.270307),
    3: (289.884, 6.27, 2.8, 93.695, 3.0, 4.549, 76.267013),
}


def rows(d5, d10, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.353, 5.94, (1.51633, 64.14)),  # 1
        (591.562, 0.15, None),
        (103.075, 1.7, (1.7859, 44.2)),
        (41.348, 8.27, (1.48749, 70.24)),
        (211.702, d5, None),  # 5
        (-241.38, 1.2, (1.7859, 44.2)),
        (17.988, 2.96, (1.84666, 23.78)),
        (88.074, 2.101, None),
        (-51.768, 1.1, (1.91082, 35.25)),
        (183.198, d10, None),  # 10
        (160.717, 3.22, (1.72916, 54.68)),
        (-90.648, 0.2, None),
        (26.431, 4.92, (1.497, 81.55)),
        (-41.142, 1.2, (1.8061, 33.27)),
        (313.76, 2.7, None),  # 15
        (0.0, 8.933, None),  # 16: stop
        (62.054, 1.1, (1.8061, 33.27)),
        (25.205, 1.242, None),
        (109.122, 4.54, (1.58913, 61.13)),
        (-57.553, 0.2, None),  # 20
        (24.527, 3.73, (1.58313, 59.37)),
        (-231.862, d22, None),
        (-100.601, 2.11, (1.84666, 23.78)),
        (-36.003, 1.952, None),
        (-32.813, 1.0, (1.755, 52.32)),  # 25
        (33.533, d26, None),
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
