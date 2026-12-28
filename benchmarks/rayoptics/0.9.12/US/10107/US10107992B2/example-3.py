"""US10107992B2/example-3: telephoto lens, 17 elements, 291.04 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 291.04 / 4.08
HALF_FIELD = 2.135

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.614, 10.6, (1.48749, 70.23)),  # 1
    (354.62, 44.96, None),
    (121.115, 3.2, (1.734, 51.47)),
    (51.291, 9.2, (1.43875, 94.93)),
    (492.362, 1.0, None),  # 5
    (63.414, 10.48, (1.43875, 94.93)),
    (-127.021, 3.06, (1.8061, 40.92)),
    (204.246, 23.99, None),
    (73.423, 2.67, (1.734, 51.47)),
    (38.139, 7.38, (1.54814, 45.79)),  # 10
    (-653.693, 4.07, None),
    (0.0, 20.35, None),  # 12: stop
    (684.319, 2.1, (1.8081, 22.76)),
    (-99.61, 0.8, (1.713, 53.87)),
    (30.683, 24.09, None),  # 15
    (35.344, 5.38, (1.43875, 94.93)),
    (-90.808, 3.94, None),
    (181.821, 2.45, (1.92286, 18.9)),
    (-68.416, 0.9, (1.618, 63.4)),
    (21.925, 4.19, None),  # 20
    (-34.422, 0.9, (1.713, 53.87)),
    (54.789, 3.11, None),
    (57.947, 7.94, (1.74951, 35.33)),
    (-24.316, 1.8, (1.92286, 20.88)),
    (-82.795, 0.2, None),  # 25
    (60.0, 8.58, (1.65412, 39.68)),
    (-26.918, 2.3, (1.92286, 20.88)),
    (-50.468, 30.12, None),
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
