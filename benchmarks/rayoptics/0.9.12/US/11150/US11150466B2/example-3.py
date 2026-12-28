"""US11150466B2/example-3: telephoto lens, 17 elements, 588 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 588 / 4
HALF_FIELD = 2.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (173.681, 16.88, (1.618, 63.4)),  # 1
    (923.66, 93.24, None),
    (119.951, 18.07, (1.437, 95.1)),
    (-336.93, 2.0, (1.72, 43.69)),
    (107.34, 1.87, None),  # 5
    (72.603, 17.12, (1.437, 95.1)),
    (750.579, 13.88, None),
    (183.029, 4.2, (1.713, 53.87)),
    (60.039, 11.9, (1.437, 95.1)),
    (139.315, 57.16, None),  # 10
    (-55.827, 3.2, (1.7725, 49.6)),
    (-646.205, 4.55, (1.89286, 20.36)),
    (-117.279, 7.47, None),
    (0.0, 42.28, None),  # 14: stop
    (80.702, 3.0, (1.72, 43.69)),  # 15
    (50.803, 10.01, (1.497, 81.54)),
    (-161.109, 8.71, None),
    (57.865, 6.8, (1.883, 40.76)),
    (-277.315, 3.0, (1.59522, 67.74)),
    (39.167, 5.46, None),  # 20
    (-130.158, 2.5, (1.83481, 42.73)),
    (106.719, 35.33, None),
    (208.59, 7.64, (1.60342, 38.03)),
    (-51.727, 2.5, (1.89286, 20.36)),
    (-80.577, 40.07, None),  # 25
    (-56.729, 2.5, (1.83481, 42.73)),
    (-389.119, 9.98, None),
    (122.996, 7.29, (1.51742, 52.43)),
    (-103.071, 41.71, None),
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
