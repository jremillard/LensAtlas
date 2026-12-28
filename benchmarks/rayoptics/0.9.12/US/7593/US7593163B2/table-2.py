"""US7593163B2/table-2: telephoto lens, 11 elements, 149.5 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 149.5 / 2
HALF_FIELD = 4.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (279.889, 9.12, (1.48749, 70.23)),  # 1
    (-653.223, 0.2, None),
    (86.709, 10.53, (1.497, 81.54)),
    (672.762, 3.06, None),
    (-372.773, 4.46, (1.78472, 25.68)),  # 5
    (115.609, 7.86, None),
    (103.086, 11.7, (1.43875, 94.93)),
    (-247.813, 1.0, None),
    (89.628, 12.3, (1.78472, 25.68)),
    (-137.907, 3.85, (1.744, 44.78)),  # 10
    (80.187, 29.7593, None),
    (36.976, 9.0, (1.6228, 57.05)),
    (548.969, 5.19, (1.71736, 29.52)),
    (30.722, 3.1, None),
    (55.913, 4.4, (1.80518, 25.42)),  # 15
    (148.254, 3.6, None),
    (0.0, 2.5, None),  # 17: stop
    (-672.762, 2.6, (1.60342, 38.03)),
    (38.839, 7.3, None),
    (104.607, 4.2, (1.788, 47.37)),  # 20
    (-301.318, 44.5951, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
