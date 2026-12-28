"""US9405108B2/example-6: camera lens, 15 elements, 10 mm, f/2.5. RayOptics 0.9.12.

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
    (50.0884, 3.237, (1.70154, 41.24)),  # 1
    (384.8019, 0.097, None),
    (35.9455, 1.015, (1.63854, 55.38)),
    (17.3466, 3.76, None),
    (108.3901, 0.894, (1.62041, 60.29)),  # 5
    (21.7691, 4.354, None),
    (-31.7646, 0.774, (1.58913, 61.14)),
    (60.9474, 10.981, None),
    (-96.9782, 0.827, (1.84661, 23.78)),
    (24.732, 5.402, (1.738, 32.26)),  # 10
    (-36.3082, 15.359, None),
    (34.6544, 2.666, (1.7495, 35.28)),
    (-217.1542, 7.002, None),
    (25.6579, 0.725, (1.48749, 70.23)),
    (15.0992, 21.494, None),  # 15
    (0.0, 7.614, None),  # 16: stop
    (111.3602, 3.449, (1.497, 81.54)),
    (-24.7471, 0.972, None),
    (-21.5612, 0.532, (1.72916, 54.68)),
    (27.6715, 0.429, None),  # 20
    (63.9589, 3.097, (1.48749, 70.23)),
    (-13.5757, 0.29, None),
    (-11.9088, 0.633, (1.788, 47.37)),
    (50.0219, 3.319, (1.53715, 74.81)),
    (-19.6002, 0.484, None),  # 25
    (121.8129, 4.03, (1.53715, 74.81)),
    (-17.3652, 0.25, None),
    (39.9649, 2.651, (1.497, 81.54)),
    (-64.6217, 8.716, None),
    (0.0, 33.841, (1.51633, 64.14)),  # 30
    (0.0, 1.45, (1.50847, 61.19)),
    (0.0, 0.00415, None),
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
