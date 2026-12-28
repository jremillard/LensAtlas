"""US9405108B2/example-9: camera lens, 14 elements, 10 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 10 / 2.3
HALF_FIELD = 23.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.6537, 2.354, (1.51742, 52.43)),  # 1
    (409.7181, 0.073, None),
    (24.3742, 0.837, (1.618, 63.33)),
    (11.4347, 2.343, None),
    (51.1421, 0.691, (1.72342, 37.95)),  # 5
    (21.8063, 2.201, None),
    (-27.5096, 1.105, (1.80518, 25.42)),
    (44.0155, 7.873, None),
    (-52.9373, 1.623, (1.80518, 25.42)),
    (-21.6979, 19.566, None),  # 10
    (36.1926, 1.473, (1.60562, 43.7)),
    (-91.009, 12.119, None),
    (0.0, 11.799, None),  # 13: stop
    (214.2251, 2.501, (1.58913, 61.14)),
    (-13.981, 1.105, (1.834, 37.16)),  # 15
    (-22.2201, 0.732, None),
    (21.9256, 0.978, (1.48749, 70.23)),
    (34.1474, 0.471, (1.58144, 40.75)),
    (12.0969, 1.901, None),
    (-9.349, 0.839, (1.804, 46.58)),  # 20
    (20.7715, 3.334, (1.497, 81.54)),
    (-14.3296, 0.0, None),
    (56.3479, 4.692, (1.497, 81.54)),
    (-13.0569, 0.438, None),
    (22.7265, 2.145, (1.497, 81.54)),  # 25
    (-106.1534, 6.623, None),
    (0.0, 25.779, (1.51633, 64.14)),
    (0.0, 1.105, (1.50847, 61.19)),
    (0.0, 0.002199, None),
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
