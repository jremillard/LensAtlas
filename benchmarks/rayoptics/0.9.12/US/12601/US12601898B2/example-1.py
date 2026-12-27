"""US12601898B2/example-1: telephoto lens, 14 elements, 145.65 mm, f/8.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 145.65 / 8.26
HALF_FIELD = 10.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (53.8153, 1.5078, (1.91082, 35.25)),  # 1
    (125.3214, 0.1001, None),
    (20.1525, 3.7877, (1.497, 81.54)),
    (162.8269, 1.2378, None),
    (-54.5472, 1.5003, (1.6968, 56.2)),  # 5
    (68.0984, 2.4123, (1.53172, 48.85)),
    (-43.3719, 0.1002, None),
    (40.6255, 1.5002, (1.91082, 35.25)),
    (13.3958, 3.2905, (1.497, 81.54)),
    (133.826, 1.5005, None),  # 10
    (0.0, 1.5, None),  # 11: stop
    (31.9091, 5.008, (1.6172, 53.93)),
    (-153.7992, 0.9999, (1.6595, 57.38)),
    (20.5896, 10.1295, None),
    (-93.2866, 2.0094, (1.85026, 32.3)),  # 15
    (-11.1108, 1.5099, (1.816, 46.55)),
    (26.5955, 1.6893, None),
    (24.7869, 3.823, (1.57501, 41.51)),
    (-16.246, 1.5, (1.6968, 56.2)),
    (53.7465, 7.0453, None),  # 20
    (49.211, 4.8109, (1.6398, 34.47)),
    (-45.0978, 3.9381, None),
    (-28.7098, 1.4003, (1.94595, 17.98)),
    (-60.3284, 33.9881, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 0.09492, None),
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
