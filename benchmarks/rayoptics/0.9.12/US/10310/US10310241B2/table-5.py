"""US10310241B2/table-5: zoom lens, 14 elements, 56.475 to 291.112 mm, f/4.6 to 6.3. RayOptics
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
    1: (56.475, 4.6, 14.6, 2.392, 53.667, 4.422, 52.790088),
    2: (131.498, 5.21, 6.1, 53.073, 23.179, 6.342, 60.196942),
    3: (291.112, 6.3, 2.7, 85.419, 3.0, 3.681, 80.528567),
}


def rows(d5, d10, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.393, 6.401, (1.51633, 64.14)),  # 1
        (902.173, 0.15, None),
        (95.93, 1.7, (1.7725, 49.6)),
        (36.721, 8.6, (1.497, 81.55)),
        (141.796, d5, None),  # 5
        (-177.869, 1.2, (1.7725, 49.6)),
        (29.098, 3.29, (1.84666, 23.78)),
        (86.418, 2.0, None),
        (-62.371, 1.1, (1.757, 47.82)),
        (-2093.121, d10, None),  # 10
        (99.539, 3.22, (1.7725, 49.6)),
        (-149.308, 0.2, None),
        (36.913, 4.92, (1.43875, 94.94)),
        (-59.665, 1.2, (1.85026, 32.27)),
        (214.161, 2.7, None),  # 15
        (0.0, 14.6, None),  # 16: stop
        (53.687, 1.1, (1.8061, 33.27)),
        (31.115, 1.02, None),
        (75.699, 4.54, (1.48749, 70.24)),
        (-52.963, 0.2, None),  # 20
        (25.649, 3.73, (1.51633, 64.14)),
        (367.504, d22, None),
        (-151.738, 2.11, (1.78472, 25.68)),
        (-43.324, 1.97, None),
        (-41.608, 1.0, (1.6968, 55.53)),  # 25
        (27.738, d26, None),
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
