"""US8482867B2/example-9: camera lens, 8 elements, 46.95 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 46.95 / 1.84
HALF_FIELD = 13.415

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.728, 3.63, (1.816, 46.62)),  # 1
    (-296.362, 0.1, None),
    (28.253, 5.23, (1.59282, 68.62)),
    (-77.351, 1.0, (1.84666, 23.78)),
    (-6928.538, 1.0, (1.5927, 35.31)),  # 5
    (34.493, 3.44, None),
    (0.0, 1.96, None),  # 7: stop
    (-98.588, 0.99, (1.497, 81.54)),
    (22.343, 18.82, None),
    (102.097, 2.78, (1.755, 52.32)),  # 10
    (-54.433, 0.1, None),
    (30.424, 3.96, (1.59282, 68.63)),
    (-69.822, 5.79, None),
    (-43.217, 1.0, (1.68893, 31.07)),
    (36.958, 8.98, None),  # 15
    (0.0, 0.65, (1.51633, 64.14)),
    (0.0, 0.85, None),
    (0.0, 0.82, (1.54424, 70.86)),
    (0.0, 0.76, (1.513, 61.08)),
    (0.0, 1.08, (1.54424, 70.86)),  # 20
    (0.0, 0.45, None),
    (0.0, 0.8, (1.507, 63.38)),
    (0.0, 0.75, None),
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
