"""US10310241B2/table-1: zoom lens, 14 elements, 56.5 to 291.188 mm, f/4.6 to 6.48. RayOptics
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
    1: (56.5, 4.6, 14.5, 2.392, 39.049, 3.01, 52.476313),
    2: (132.085, 5.14, 6.0, 53.371, 18.199, 5.736, 57.973426),
    3: (291.188, 6.48, 2.7, 79.101, 3.044, 3.31, 81.827997),
}


def rows(d5, d10, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.223, 5.94, (1.51633, 64.14)),  # 1
        (990.033, 0.15, None),
        (119.74, 1.7, (1.7859, 44.2)),
        (41.913, 8.27, (1.48749, 70.24)),
        (533.575, d5, None),  # 5
        (-200.863, 1.2, (1.79952, 42.22)),
        (20.538, 2.96, (1.84666, 23.78)),
        (77.368, 2.101, None),
        (-49.938, 1.1, (1.804, 46.58)),
        (3743.504, d10, None),  # 10
        (74.271, 3.22, (1.72916, 54.68)),
        (-101.46, 0.2, None),
        (33.328, 4.92, (1.497, 81.55)),
        (-58.601, 1.2, (1.8061, 33.27)),
        (97.682, 2.7, None),  # 15
        (0.0, 15.026, None),  # 16: stop
        (78.451, 1.1, (1.8061, 33.27)),
        (30.401, 1.242, None),
        (67.476, 4.54, (1.58913, 61.13)),
        (-67.476, 0.2, None),  # 20
        (26.356, 3.73, (1.58313, 59.37)),
        (200.093, d22, None),
        (-225.082, 2.11, (1.78472, 25.68)),
        (-47.838, 1.968, None),
        (-44.791, 1.0, (1.6968, 55.53)),  # 25
        (29.861, d26, None),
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
