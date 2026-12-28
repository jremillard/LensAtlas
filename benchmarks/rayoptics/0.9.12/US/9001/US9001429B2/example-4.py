"""US9001429B2/example-4: camera lens, 16 elements, 20 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 20 / 2.7
HALF_FIELD = 38.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (92.9313, 5.8, (1.80518, 25.42)),  # 1
    (58.5983, 11.0164, None),
    (78.0949, 17.5418, (1.62004, 36.26)),
    (658.6329, 0.686, None),
    (61.0537, 5.2, (1.7725, 49.6)),  # 5
    (34.3981, 9.7167, None),
    (88.5707, 4.2, (1.7725, 49.6)),
    (38.3585, 8.9521, None),
    (-458.1835, 4.0, (1.7725, 49.6)),
    (56.0705, 19.526, None),  # 10
    (213.8746, 16.8717, (1.62041, 60.29)),
    (-31.0021, 3.9, (1.53172, 48.84)),
    (51.924, 18.5109, None),
    (93.6387, 3.4, (1.80518, 25.42)),
    (40.5256, 17.9222, (1.801, 34.97)),  # 15
    (-91.0044, 10.9951, None),
    (47.8009, 3.6, (1.48749, 70.23)),
    (31.9554, 35.3672, None),
    (0.0, 31.5855, None),  # 19: stop
    (62.0659, 16.5785, (1.43875, 94.93)),  # 20
    (-73.3, 7.2554, None),
    (100.7173, 3.2, (1.7432, 49.34)),
    (30.5171, 15.1428, (1.497, 81.54)),
    (-77.3912, 3.9024, None),
    (-43.0001, 2.9, (1.744, 44.78)),  # 25
    (37.0225, 13.0949, (1.497, 81.54)),
    (-77.4564, 0.3074, None),
    (55.641, 14.0337, (1.497, 81.54)),
    (-64.2454, 40.135764, None),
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
