"""US9557539B2/table-7: camera lens, 10 elements, 20 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 20 / 2.8
HALF_FIELD = 14.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.997, 1.0, (1.48749, 70.2)),  # 1
    (11.79, 4.904, None),
    (19.484, 3.061, (1.741, 52.7)),
    (-34.537, 0.103, None),
    (13.653, 2.027, (1.816, 46.6)),  # 5
    (18.584, 1.711, None),
    (-54.876, 1.0, (1.6131, 44.4)),
    (9.175, 2.976, None),
    (-8.572, 1.0, (1.6131, 44.4)),
    (32.812, 2.821, (1.497, 81.6)),  # 10
    (-12.593, 0.153, None),
    (84.638, 2.688, (1.435, 95)),
    (-13.078, 0.1, None),
    (36.61, 2.533, (1.43875, 95)),
    (-21.582, 1.8, None),  # 15
    (0.0, 2.209, None),  # 16: stop
    (45.603, 1.395, (1.65412, 39.7)),
    (16.441, 1.385, None),
    (22.314, 2.09, (1.7725, 49.6)),
    (156.779, 13.795, None),  # 20
    (0.0, 1.05, (1.51633, 64.1)),
    (0.0, 1.000996, None),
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
