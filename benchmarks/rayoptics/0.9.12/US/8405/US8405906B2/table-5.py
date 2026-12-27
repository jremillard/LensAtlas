"""US8405906B2/table-5: camera lens, 19 elements, 71.4 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 71.4 / 2.9
HALF_FIELD = 17.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (213.2625, 2.0, (1.85026, 32.35)),  # 1
    (83.9093, 10.0, (1.49782, 82.52)),
    (1658.5174, 0.1, None),
    (104.1537, 8.5, (1.49782, 82.52)),
    (-20142.024, 0.1, None),  # 5
    (84.2773, 7.5, (1.603001, 65.46)),
    (817.7984, 2.0, None),
    (313.9238, 2.2, (1.834807, 42.72)),
    (33.5757, 7.661, None),
    (-75.7612, 2.0, (1.48749, 70.41)),  # 10
    (40.6855, 6.0, (1.84666, 23.78)),
    (390.5792, 4.407, None),
    (-46.5395, 2.2, (1.62299, 58.22)),
    (-158.044, 31.317, None),
    (-2307.6586, 4.5, (1.76684, 46.8)),  # 15
    (-104.6037, 0.1, None),
    (151.1718, 7.5, (1.49782, 82.52)),
    (-57.3586, 2.0, (1.834, 37.16)),
    (-129.0561, 21.434, None),
    (0.0, 1.0, None),  # 20: stop
    (60.0, 2.0, (1.72825, 28.46)),
    (28.8113, 9.0, (1.71995, 50.23)),
    (233.9935, 29.871, None),
    (-1052.9199, 5.0, (1.84666, 23.78)),
    (-31.3846, 2.0, (1.800999, 34.96)),  # 25
    (57.3306, 5.246, None),
    (154.0318, 2.0, (1.834807, 42.72)),
    (43.026, 8.0, (1.49782, 82.52)),
    (-84.8918, 0.1, None),
    (41.1435, 8.0, (1.49782, 82.52)),  # 30
    (-345.8327, 10.0, None),
    (-46.4776, 2.0, (1.79952, 42.24)),
    (-74.9722, 53.464932, None),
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
