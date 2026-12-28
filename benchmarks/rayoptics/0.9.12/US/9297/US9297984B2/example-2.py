"""US9297984B2/example-2: telephoto lens, 16 elements, 293.991 mm, f/3.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 293.991 / 3.79
HALF_FIELD = 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (129.053, 6.5, (1.48749, 70.23)),  # 1
    (524.363, 9.0, None),
    (54.665, 11.5, (1.497, 81.54)),
    (227.526, 2.0, (1.83481, 42.71)),
    (127.067, 22.0, None),  # 5
    (65.938, 2.0, (1.801, 34.97)),
    (30.235, 11.51, (1.497, 81.54)),
    (333.862, 13.109, None),
    (101.957, 6.63, (1.84666, 23.78)),
    (-55.37, 2.0, (1.801, 34.97)),  # 10
    (150.959, 1.85, None),
    (-226.65, 1.5, (1.8, 29.84)),
    (137.511, 18.804, None),
    (0.0, 6.0, None),  # 14: stop
    (-172.777, 2.409, (1.84666, 23.78)),  # 15
    (-40.436, 0.1, None),
    (-42.309, 0.9, (1.7725, 49.6)),
    (40.347, 35.785, None),
    (68.843, 3.787, (1.883, 40.76)),
    (-129.27, 0.954, None),  # 20
    (-70.637, 1.0, (1.92286, 18.9)),
    (-1887.125, 0.1, None),
    (65.708, 4.0, (1.60311, 60.64)),
    (-108.573, 2.5, None),
    (123.098, 3.866, (1.71736, 29.52)),  # 25
    (-41.995, 0.1, None),
    (-41.898, 1.0, (1.883, 40.76)),
    (43.554, 16.332, None),
    (-94.313, 2.61, (1.60342, 38.03)),
    (-44.999, 38.72103, None),  # 30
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
