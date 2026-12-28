"""US11150466B2/example-2: telephoto lens, 17 elements, 490 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 490 / 4
HALF_FIELD = 2.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (198.887, 12.42, (1.618, 63.4)),  # 1
    (2935.195, 69.51, None),
    (132.429, 16.99, (1.437, 95.1)),
    (-230.16, 2.49, (1.713, 53.87)),
    (191.704, 1.69, None),  # 5
    (92.135, 14.23, (1.437, 95.1)),
    (-1701.379, 28.83, None),
    (112.729, 2.8, (1.79952, 42.22)),
    (39.967, 12.26, (1.437, 95.1)),
    (102.785, 47.44, None),  # 10
    (-103.357, 2.4, (1.6779, 55.34)),
    (90.91, 3.8, (1.89286, 20.36)),
    (282.493, 6.2, None),
    (0.0, 34.87, None),  # 14: stop
    (68.655, 2.2, (1.72, 41.98)),  # 15
    (46.688, 7.52, (1.497, 81.54)),
    (-132.372, 7.48, None),
    (60.893, 6.41, (1.883, 40.76)),
    (-128.889, 2.0, (1.59522, 67.74)),
    (29.059, 5.24, None),  # 20
    (-64.743, 2.0, (1.713, 53.87)),
    (544.729, 7.64, None),
    (126.785, 8.62, (1.59551, 39.24)),
    (-28.785, 1.8, (1.84666, 23.88)),
    (-49.89, 30.04, None),  # 25
    (-45.013, 1.8, (1.8322, 40.1)),
    (410.829, 8.28, None),
    (133.782, 9.81, (1.51742, 52.43)),
    (-50.319, 38.46, None),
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
