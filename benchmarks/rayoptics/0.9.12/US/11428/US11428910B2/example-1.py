"""US11428910B2/example-1: telephoto lens, 17 elements, 392 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 392 / 2.9
HALF_FIELD = 3.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (147.291, 15.31, (1.59522, 67.74)),  # 1
    (497.553, 135.95, None),
    (93.917, 15.46, (1.437, 95.1)),
    (-169.659, 1.5, (1.8061, 33.27)),
    (85.058, 2.78, None),  # 5
    (81.98, 11.17, (1.437, 95.1)),
    (0.0, 30.12, None),
    (64.7, 7.23, (1.89286, 20.36)),
    (117.746, 0.2, None),
    (53.244, 2.0, (1.834, 37.16)),  # 10
    (34.348, 8.98, (1.437, 95.1)),
    (71.295, 7.95, None),
    (0.0, 5.0, None),  # 13: stop
    (-424.241, 1.6, (1.618, 63.4)),
    (56.377, 38.46, None),  # 15
    (192.506, 1.4, (1.89286, 20.36)),
    (120.766, 4.96, (1.51742, 52.43)),
    (-71.885, 1.0, None),
    (61.529, 4.26, (1.8061, 33.27)),
    (-244.681, 1.2, (1.53775, 74.7)),  # 20
    (29.916, 6.46, None),
    (-88.814, 1.2, (1.72916, 54.68)),
    (62.251, 2.54, None),
    (94.888, 4.0, (1.65412, 39.68)),
    (-343.957, 6.25, None),  # 25
    (45.503, 9.29, (1.64769, 33.79)),
    (-81.9, 1.7, (1.8081, 22.76)),
    (81.305, 6.55, None),
    (64.484, 5.47, (1.56732, 42.82)),
    (294.428, 39.0, None),  # 30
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
