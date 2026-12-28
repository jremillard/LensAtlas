"""US9395520B2/example-3: telephoto lens, 19 elements, 296.636 mm, f/4.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 296.636 / 4.13
HALF_FIELD = 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.0, 6.5, (1.48749, 70.23)),  # 1
    (163.286, 8.7, None),
    (67.218, 12.0, (1.48749, 70.23)),
    (-1613.765, 2.0, (1.7725, 49.6)),
    (219.58, 26.2, None),  # 5
    (65.771, 2.0, (1.8044, 39.59)),
    (35.383, 11.5, (1.43875, 94.93)),
    (-297.854, 1.0, None),
    (0.0, 0.1, None),
    (46.341, 7.3, (1.43875, 94.93)),  # 10
    (-244.075, 2.0, (1.755, 52.32)),
    (86.236, 1.6, None),
    (0.0, 1.0, None),
    (-155.994, 2.0, (1.834, 37.16)),
    (43.082, 6.005, (1.74, 28.3)),  # 15
    (-186.865, 0.0, None),
    (0.0, 10.058, None),
    (0.0, 12.186, None),  # 18: stop
    (151.273, 2.2, (1.84666, 23.78)),
    (-169.72, 0.1, None),  # 20
    (-169.72, 0.9, (1.804, 46.57)),
    (27.611, 20.399, None),
    (31.737, 1.0, (1.92286, 18.9)),
    (22.839, 4.9, (1.57135, 52.95)),
    (-187.931, 0.1, None),  # 25
    (0.0, 3.272, None),
    (78.111, 3.3, (1.84666, 23.78)),
    (-49.169, 0.1, None),
    (-49.169, 0.9, (1.7725, 49.6)),
    (19.331, 4.379, None),  # 30
    (-27.665, 0.8, (1.72916, 54.68)),
    (188.751, 3.3, None),
    (71.535, 3.85, (1.6668, 33.05)),
    (-73.227, 1.0, None),
    (51.022, 8.1, (1.53172, 48.84)),  # 35
    (-24.541, 1.5, (1.92286, 18.9)),
    (-35.734, 32.819626, None),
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
