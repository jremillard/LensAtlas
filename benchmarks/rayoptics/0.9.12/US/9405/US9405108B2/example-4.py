"""US9405108B2/example-4: camera lens, 16 elements, 10 mm, f/2.5. RayOptics 0.9.12.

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
HALF_FIELD = 31.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.6244, 4.17, (1.62299, 58.16)),  # 1
    (342.8017, 0.107, None),
    (38.4051, 1.147, (1.618, 63.33)),
    (17.8824, 4.848, None),
    (82.6651, 0.965, (1.71299, 53.87)),  # 5
    (22.3424, 6.268, None),
    (-25.5241, 0.857, (1.618, 63.33)),
    (195.3033, 6.954, None),
    (-57.4995, 0.97, (1.84661, 23.78)),
    (36.2694, 6.107, (1.7495, 35.33)),  # 10
    (-28.6044, 15.673, None),
    (36.6738, 2.742, (1.71736, 29.52)),
    (-286.0788, 1.765, None),
    (34.3412, 0.804, (1.497, 81.54)),
    (18.7183, 34.389, None),  # 15
    (0.0, 8.975, None),  # 16: stop
    (139.0259, 2.143, (1.497, 81.54)),
    (-29.3123, 0.931, None),
    (-27.4161, 0.536, (1.788, 47.37)),
    (27.6022, 0.493, None),  # 20
    (61.9035, 2.88, (1.51742, 52.43)),
    (-16.0045, 0.454, None),
    (-12.994, 0.648, (1.788, 47.37)),
    (27.7002, 3.574, (1.618, 63.33)),
    (-25.4591, 0.0, None),  # 25
    (65.3022, 3.855, (1.618, 63.33)),
    (-21.3736, 0.269, None),
    (46.6856, 0.755, (1.71299, 53.87)),
    (21.6274, 4.635, (1.497, 81.54)),
    (-37.7068, 9.646, None),  # 30
    (0.0, 37.509, (1.51633, 64.14)),
    (0.0, 1.608, (1.50847, 61.19)),
    (0.0, 0.004183, None),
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
