"""US9405108B2/example-5: camera lens, 15 elements, 10 mm, f/2.5. RayOptics 0.9.12.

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
HALF_FIELD = 28.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.0437, 3.35, (1.67003, 47.23)),  # 1
    (330.2142, 0.097, None),
    (34.7902, 1.015, (1.62299, 58.16)),
    (16.7348, 3.911, None),
    (117.0256, 0.89, (1.62041, 60.29)),  # 5
    (22.4972, 4.23, None),
    (-32.0741, 0.774, (1.62299, 58.16)),
    (60.4108, 11.67, None),
    (-119.2924, 0.779, (1.84661, 23.78)),
    (24.8416, 5.371, (1.738, 32.26)),  # 10
    (-37.261, 15.386, None),
    (34.9176, 2.678, (1.7495, 35.28)),
    (-188.1975, 6.73, None),
    (25.4222, 0.725, (1.48749, 70.23)),
    (14.8481, 21.43, None),  # 15
    (0.0, 7.735, None),  # 16: stop
    (113.1459, 2.379, (1.497, 81.54)),
    (-24.3331, 0.941, None),
    (-21.3273, 0.532, (1.7432, 49.34)),
    (26.4153, 0.45, None),  # 20
    (65.3902, 3.128, (1.51633, 64.14)),
    (-13.4188, 0.28, None),
    (-11.7678, 0.633, (1.7725, 49.6)),
    (71.536, 3.486, (1.497, 81.54)),
    (-18.6012, 0.793, None),  # 25
    (124.6524, 4.046, (1.497, 81.54)),
    (-17.0531, 0.244, None),
    (39.7147, 2.683, (1.497, 81.54)),
    (-63.1218, 8.717, None),
    (0.0, 33.841, (1.51633, 64.14)),  # 30
    (0.0, 1.45, (1.50847, 61.19)),
    (0.0, 0.002766, None),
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
