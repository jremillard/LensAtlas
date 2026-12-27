"""US12601898B2/example-5: telephoto lens, 12 elements, 145.61 mm, f/8.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 145.61 / 8.25
HALF_FIELD = 10.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.8926, 1.5145, (1.91082, 35.25)),  # 1
    (123.9441, 0.0999, None),
    (19.8428, 3.7927, (1.497, 81.54)),
    (142.0566, 1.2131, None),
    (-53.7057, 1.5002, (1.72916, 54.68)),  # 5
    (58.1737, 2.569, (1.54814, 45.78)),
    (-41.2893, 0.1346, None),
    (40.5119, 1.5834, (1.91082, 35.25)),
    (13.8266, 3.1481, (1.497, 81.54)),
    (116.2065, 1.5005, None),  # 10
    (0.0, 1.8592, None),  # 11: stop
    (33.1473, 4.7492, (1.703, 52.38)),
    (21.2486, 8.9229, None),
    (-124.2948, 1.5001, (1.7725, 49.61)),
    (28.9818, 1.6142, None),  # 15
    (20.9913, 3.7527, (1.60342, 38.03)),
    (-13.9523, 1.5002, (1.72916, 54.68)),
    (44.696, 10.9657, None),
    (62.5055, 3.5148, (1.84667, 23.79)),
    (-79.2801, 3.8686, None),  # 20
    (-31.3257, 1.4001, (1.94595, 17.98)),
    (-82.0545, 35.6132, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 0.052966, None),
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
