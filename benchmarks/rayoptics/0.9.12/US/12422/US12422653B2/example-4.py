"""US12422653B2/example-4: zoom lens, 17 elements, 28.8 to 80 mm, f/3.97 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17, d20, d25, d30, d33
    1: (28.8, 3.97, 16.9, 0.2, 18.94, 2.12, 7.59, 1.09, 1.47, 26.18),
    2: (41.37, 3.94, 11.94, 6.54, 12.7, 2.02, 7.34, 2.14, 1.39, 25.45),
    3: (80.0, 4.0, 6.24, 14.11, 1.27, 5.87, 6.24, 1.28, 1.39, 27.41),
}


def rows(d7, d14, d17, d20, d25, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.1, None),  # 1
        (50.402, 1.92, (1.8081, 22.8)),
        (35.017, 4.14, None),
        (61.018, 3.6, (1.59522, 67.7)),
        (-198.013, 0.1, None),  # 5
        (27.196, 5.68, (1.43875, 94.7)),
        (-272.077, d7, None),
        (-355.44, 1.0, (1.85026, 32.3)),
        (15.895, 3.19, None),
        (-22.643, 1.0, (1.51633, 64.1)),  # 10
        (20.214, 2.59, (1.8081, 22.8)),
        (-80.071, 0.76, None),
        (-29.267, 0.84, (1.72916, 54.7)),
        (-57.323, d14, None),
        (60.994, 3.23, (1.734, 51.5)),  # 15
        (-15.526, 0.97, (1.8919, 37.1)),
        (-41.517, d17, None),
        (0.0, 11.32, None),  # 18: stop
        (0.0, 15.0, None),
        (0.0, d20, None),  # 20
        (27.859, 2.49, (1.53775, 74.7)),
        (-38.892, 0.1, None),
        (25.863, 2.81, (1.43875, 94.7)),
        (-27.911, 1.03, (1.85478, 24.8)),
        (771.99, d25, None),  # 25
        (38.655, 2.8, (1.74, 28.3)),
        (-19.882, 0.82, (1.70154, 41.2)),
        (13.777, 3.68, None),
        (-20.635, 0.78, (1.6968, 55.5)),
        (-69.361, d30, None),  # 30
        (40.925, 0.78, (1.9165, 31.6)),
        (38.915, 1.54, (1.7936, 37.1)),
        (-134.889, d33, None),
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
