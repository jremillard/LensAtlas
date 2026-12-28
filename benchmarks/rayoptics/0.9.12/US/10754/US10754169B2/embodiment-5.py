"""US10754169B2/embodiment-5: telephoto lens, 13 elements, 290.9 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 290.9 / 2.88
HALF_FIELD = 4.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (199.824, 8.43, (1.48749, 70.2)),  # 1
    (1198.093, 0.15, None),
    (85.877, 21.74, (1.43875, 94.9)),
    (-442.638, 10.04, None),
    (-365.863, 2.4, (1.67003, 47.2)),  # 5
    (259.063, 38.82, None),
    (68.899, 7.73, (2.001, 29.1)),
    (352.468, 0.76, None),
    (620.96, 2.4, (1.738, 32.3)),
    (42.14, 23.39, None),  # 10
    (59.08, 1.2, (1.57501, 41.5)),
    (28.43, 11.48, (1.58913, 61.1)),
    (195.411, 9.57, None),
    (0.0, 1.5, None),  # 14: stop
    (474.739, 1.0, (1.83481, 42.7)),  # 15
    (54.044, 4.63, None),
    (-72.446, 5.38, (1.80809, 22.8)),
    (-27.587, 1.0, (1.738, 32.3)),
    (184.441, 2.32, None),
    (100.789, 8.01, (1.48749, 70.2)),  # 20
    (-36.562, 1.2, (1.80518, 25.5)),
    (-55.807, 33.25, None),
    (143.591, 9.67, (1.84666, 23.8)),
    (-1039.96, 77.08, None),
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
