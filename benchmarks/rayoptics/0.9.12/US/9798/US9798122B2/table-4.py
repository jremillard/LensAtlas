"""US9798122B2/table-4: zoom lens, 19 elements, 72.1 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d7, d15, d20, d22, d35
    1: (72.1, 2.9, 17.2, 2.5, 26.74, 5.31, 30.57, 43.438042),
    2: (100.0, 2.9, 12.2, 19.58, 20.91, 7.99, 16.63, 43.448764),
    3: (194.0, 2.9, 6.2, 41.66, 2.0, 18.46, 3.0, 43.449991),
}


def rows(d7, d15, d20, d22, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1052.998, 2.9, (1.72047, 34.7)),  # 1
        (88.327, 9.51, (1.497, 81.6)),
        (431.124, 2.03, None),
        (137.001, 9.16, (1.49782, 82.6)),
        (-281.758, 0.2, None),  # 5
        (88.569, 8.22, (1.618, 63.4)),
        (636.494, d7, None),
        (-651.05, 6.07, (1.834, 37.2)),
        (-49.578, 1.3, (1.7725, 49.6)),
        (61.763, 4.69, None),  # 10
        (-241.851, 1.3, (1.618, 63.4)),
        (39.859, 6.66, (1.80518, 25.4)),
        (1735.761, 3.12, None),
        (-66.909, 1.3, (1.8061, 40.9)),
        (161.538, d15, None),  # 15
        (203.183, 5.49, (1.804, 46.6)),
        (-78.09, 0.11, None),
        (-489.495, 5.85, (1.497, 81.6)),
        (-50.693, 1.3, (1.84666, 23.8)),
        (-89.448, d20, None),  # 20
        (-71.279, 1.7, (1.717, 47.9)),
        (-143.847, d22, None),
        (0.0, 0.0, None),  # 23: stop
        (40.535, 7.07, (1.618, 63.4)),
        (-385.374, 0.1, None),  # 25
        (42.343, 5.48, (1.497, 81.6)),
        (103.873, 1.77, None),
        (-407.896, 1.4, (1.72342, 38)),
        (41.41, 29.47, None),
        (96.293, 4.27, (1.59522, 67.7)),  # 30
        (-99.999, 7.27, None),
        (-33.048, 1.2, (1.804, 46.6)),
        (-100.848, 0.2, None),
        (188.052, 3.56, (1.80518, 25.4)),
        (-645.973, d35, None),  # 35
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
