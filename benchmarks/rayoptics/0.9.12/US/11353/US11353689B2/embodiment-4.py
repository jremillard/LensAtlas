"""US11353689B2/embodiment-4: camera lens, 14 elements, 80.55 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 80.55 / 1.95
HALF_FIELD = 18.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (97.293, 6.5, (1.90525, 35.04)),  # 1
    (215.832, 1.5, None),
    (54.836, 4.416, (1.883, 40.76)),
    (79.859, 0.4, None),
    (34.329, 6.788, (1.53775, 74.7)),  # 5
    (125.255, 4.5, (1.738, 32.33)),
    (27.129, 5.081, None),
    (612.768, 10.5, (1.53775, 74.7)),
    (-54.483, 3.8, (1.834, 37.21)),
    (-136.953, 4.193, None),  # 10
    (0.0, 5.549, None),  # 11: stop
    (-55.556, 2.0, (1.69895, 30.13)),
    (-227.706, 8.574, (1.883, 40.76)),
    (-71.687, 0.3, None),
    (204.756, 1.8, (1.56732, 42.82)),  # 15
    (67.611, 8.051, (1.90525, 35.04)),
    (142.857, 2.133, None),
    (627.191, 4.192, (1.72916, 54.68)),
    (-100.0, 1.488, None),
    (160.224, 8.851, (1.883, 40.76)),  # 20
    (-34.561, 2.2, (1.60342, 38.03)),
    (134.531, 6.671, None),
    (-35.0, 2.5, (1.62004, 36.26)),
    (-134.495, 18.2, None),
    (0.0, 1.8, (1.5168, 64.2)),  # 25
    (0.0, 0.5, None),
    (0.0, 0.0376, None),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
