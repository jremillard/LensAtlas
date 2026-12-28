"""US11415813B2/example-2: camera lens, 16 elements, 80.01 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 80.01 / 2.9
HALF_FIELD = 15.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1141.331, 3.12, (2.00069, 25.5)),  # 1
    (-170.373, 0.3, None),
    (62.816, 3.89, (1.56907, 71.3)),
    (682.652, 2.19, None),
    (-144.504, 1.49, (1.75211, 25.1)),  # 5
    (40.711, 2.85, None),
    (70.627, 1.49, (1.963, 24.1)),
    (46.406, 5.02, (1.618, 63.4)),
    (-88.877, 1.47, None),
    (35.072, 3.39, (1.72916, 54.7)),  # 10
    (201.856, 2.56, None),
    (-280.066, 1.18, (1.883, 40.8)),
    (45.199, 1.79, None),
    (-583.132, 1.0, (1.863, 41.5)),
    (24.759, 3.51, (1.92286, 18.9)),  # 15
    (94.998, 19.56, None),
    (0.0, 1.49, None),  # 17: stop
    (129.932, 3.72, (1.7725, 49.6)),
    (-51.02, 0.2, None),
    (57.349, 5.89, (1.64, 60.1)),  # 20
    (-23.551, 1.2, (1.80518, 25.4)),
    (-58.093, 1.56, None),
    (-48.448, 3.5, (2.0033, 28.3)),
    (-23.612, 1.1, (1.6779, 50.7)),
    (65.89, 27.26, None),  # 25
    (-21.027, 1.5, (1.963, 24.1)),
    (23285.436, 0.65, None),
    (167.356, 7.07, (1.83481, 42.7)),
    (-34.489, 13.72, None),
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
