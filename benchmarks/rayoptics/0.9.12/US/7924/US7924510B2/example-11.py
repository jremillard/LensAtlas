"""US7924510B2/example-11: camera lens, 6 elements, 5.72 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.72 / 1.5
HALF_FIELD = 27.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-45.5, 0.68491, (1.7725, 49.6)),  # 1
    (6.5206, 3.40389, None),
    (-145.334, 3.99782, (1.801, 35)),
    (-15.6675, 0.23525, None),
    (7.3609, 3.84567, (1.755, 52.3)),  # 5
    (-31.7047, 1.22809, None),
    (0.0, 0.69968, None),  # 7: stop
    (-8.4042, 0.61207, (1.9068, 21.2)),
    (8.4042, 0.53848, None),
    (-100.111, 1.84841, (1.83481, 42.7)),  # 10
    (-7.9919, 0.1, None),
    (9.2682, 3.99955, (1.755, 52.3)),
    (-27.5287, 5.600847, None),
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
