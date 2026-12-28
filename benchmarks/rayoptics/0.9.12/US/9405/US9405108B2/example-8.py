"""US9405108B2/example-8: camera lens, 14 elements, 10 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 10 / 2.5
HALF_FIELD = 24.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.0359, 2.779, (1.63854, 55.38)),  # 1
    (-115.0091, 0.582, None),
    (29.1697, 0.884, (1.71299, 53.87)),
    (13.8954, 3.946, None),
    (-25.7555, 0.851, (1.80518, 25.42)),  # 5
    (26.7993, 6.95, None),
    (-17.9988, 0.897, (1.62299, 58.16)),
    (-98.3079, 2.461, (1.738, 32.26)),
    (-18.2535, 11.715, None),
    (44.0536, 2.374, (1.72047, 34.71)),  # 10
    (-44.0536, 0.643, None),
    (-37.9866, 0.788, (1.60342, 38.03)),
    (-101.6, 31.178, None),
    (40.6142, 1.795, (1.497, 81.54)),
    (-44.7319, 0.794, None),  # 15
    (0.0, 1.986, None),  # 16: stop
    (-19.8048, 1.144, (1.51742, 52.43)),
    (16.9153, 0.589, None),
    (90.5883, 3.688, (1.53715, 74.81)),
    (-8.1797, 0.02, None),  # 20
    (-8.1196, 1.195, (1.788, 47.37)),
    (40.3923, 3.698, (1.53715, 74.81)),
    (-20.8848, 0.207, None),
    (96.4056, 4.111, (1.53715, 74.81)),
    (-15.2648, 0.475, None),  # 25
    (37.1467, 1.986, (1.497, 81.54)),
    (-71.0526, 7.159, None),
    (0.0, 27.802, (1.51633, 64.14)),
    (0.0, 1.192, (1.50847, 61.19)),
    (0.0, 0.001564, None),  # 30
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
