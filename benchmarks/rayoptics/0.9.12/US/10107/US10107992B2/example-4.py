"""US10107992B2/example-4: telephoto lens, 17 elements, 291 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 291 / 4.08
HALF_FIELD = 2.135

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (84.042, 10.54, (1.48749, 70.23)),  # 1
    (355.169, 45.98, None),
    (117.315, 3.2, (1.734, 51.47)),
    (50.625, 9.17, (1.43875, 94.93)),
    (436.317, 1.0, None),  # 5
    (62.921, 10.37, (1.43875, 94.93)),
    (-126.963, 3.06, (1.8061, 40.92)),
    (220.101, 23.97, None),
    (77.092, 2.61, (1.734, 51.47)),
    (39.084, 7.18, (1.54814, 45.79)),  # 10
    (-608.54, 3.53, None),
    (0.0, 20.3, None),  # 12: stop
    (785.048, 2.1, (1.8081, 22.76)),
    (-97.884, 0.8, (1.713, 53.87)),
    (30.77, 23.99, None),  # 15
    (35.022, 5.52, (1.43875, 94.93)),
    (-88.54, 3.94, None),
    (272.276, 2.45, (1.92286, 20.88)),
    (-57.482, 0.9, (1.618, 63.4)),
    (22.993, 3.96, None),  # 20
    (-35.578, 0.9, (1.6968, 55.53)),
    (47.71, 3.28, None),
    (55.325, 8.11, (1.74951, 35.33)),
    (-23.482, 1.8, (1.92286, 20.88)),
    (-79.458, 0.3, None),  # 25
    (55.293, 8.49, (1.59551, 39.24)),
    (-27.707, 2.3, (1.92286, 20.88)),
    (-47.799, 29.45, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),  # 30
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
