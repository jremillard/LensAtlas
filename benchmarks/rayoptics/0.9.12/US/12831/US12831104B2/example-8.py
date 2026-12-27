"""US12831104B2/example-8: camera lens, 8 elements, 82.01 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 82.01 / 2.05
HALF_FIELD = 16.3765

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.76, 5.102, (1.755, 52.32)),  # 1
    (207.7589, 0.1, None),
    (43.397, 4.415, (1.618, 63.33)),
    (120.3692, 0.1, None),
    (35.5101, 6.189, (1.5928, 68.62)),  # 5
    (-216.6911, 2.098, (1.9053, 35.04)),
    (28.2895, 5.24, None),
    (0.0, 1.985, None),  # 8: stop
    (5405.8128, 1.0, (1.4875, 70.23)),
    (35.3627, 16.324, None),  # 10
    (41.256, 9.0, (1.5174, 52.43)),
    (-51.983, 10.523, None),
    (98.4043, 2.467, (1.859, 22.73)),
    (222.898, 5.552, None),
    (-31.6093, 3.0, (1.8502, 30.05)),  # 15
    (-173.6461, 14.0, None),
    (0.0, 1.6, (1.5168, 63.88)),
    (0.0, 1.335328, None),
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
