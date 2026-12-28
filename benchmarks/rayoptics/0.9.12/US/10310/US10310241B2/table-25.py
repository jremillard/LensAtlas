"""US10310241B2/table-25: zoom lens, 16 elements, 54.95 to 291.09 mm, f/4 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d25, d29
    1: (54.95, 4.0, 15.1, 2.0, 2.452, 51.451, 5.02, 52.81788),
    2: (139.85, 4.86, 5.7, 26.455, 15.849, 22.194, 6.361, 67.337312),
    3: (291.09, 5.85, 2.8, 51.24, 15.519, 3.0, 4.102, 89.127519),
}


def rows(d5, d8, d13, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.128, 6.401, (1.51633, 64.14)),  # 1
        (525.186, 0.15, None),
        (100.847, 1.7, (1.79952, 42.22)),
        (43.884, 7.527, (1.48749, 70.24)),
        (321.688, d5, None),  # 5
        (107.759, 1.7, (1.744, 44.79)),
        (51.867, 4.85, (1.48749, 70.24)),
        (-615.486, d8, None),
        (-175.204, 1.2, (1.7725, 49.6)),
        (22.413, 3.29, (1.84666, 23.78)),  # 10
        (64.808, 2.0, None),
        (-52.204, 1.1, (1.7725, 49.6)),
        (552.401, d13, None),
        (62.895, 3.22, (1.7725, 49.6)),
        (-218.483, 5.0, None),  # 15
        (36.531, 4.92, (1.497, 81.55)),
        (-57.196, 1.2, (1.85026, 32.27)),
        (82.066, 2.7, None),
        (0.0, 14.387, None),  # 19: stop
        (84.372, 1.1, (1.834, 37.34)),  # 20
        (37.252, 1.02, None),
        (195.08, 4.54, (1.59522, 67.73)),
        (-49.305, 0.2, None),
        (28.817, 3.73, (1.618, 63.33)),
        (294.452, d25, None),  # 25
        (-132.364, 2.11, (1.78472, 25.68)),
        (-43.004, 1.97, None),
        (-40.156, 1.0, (1.6968, 55.53)),
        (39.612, d29, None),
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
