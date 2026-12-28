"""US10254520B2/example-4: camera lens, 18 elements, 79.99 mm, f/4.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 79.99 / 4.53
HALF_FIELD = 14.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.047, 1.809, (1.84666, 23.8)),  # 1
    (51.276, 0.197, None),
    (52.188, 7.381, (1.49782, 82.57)),
    (256.459, 0.1, None),
    (105.571, 5.077, (1.48749, 70.31)),  # 5
    (-828.866, 2.0, None),
    (86.6, 1.0, (1.6968, 55.52)),
    (29.932, 9.019, None),
    (-51.861, 1.0, (1.456, 91.36)),
    (104.632, 15.308, None),  # 10
    (46.766, 4.902, (1.84666, 23.8)),
    (-113.685, 5.507, None),
    (-70.862, 7.42, (1.456, 91.36)),
    (-52.828, 1.0, (1.79504, 28.69)),
    (329.341, 2.504, None),  # 15
    (-34.709, 1.0, (1.902, 25.26)),
    (-86.976, 11.236, None),
    (0.0, 1.0, None),  # 18: stop
    (137.08, 4.554, (1.49782, 82.57)),
    (-47.877, 1.999, None),  # 20
    (67.075, 3.927, (1.95, 29.37)),
    (27.764, 6.518, (1.6393, 44.83)),
    (-137.693, 24.332, None),
    (-35.058, 1.0, (1.68893, 31.16)),
    (-79.902, 0.1, None),  # 25
    (54.365, 4.553, (1.49782, 82.57)),
    (-247.547, 8.1, None),
    (-106.325, 2.409, (1.90265, 35.72)),
    (-58.138, 17.732, None),
    (97.294, 2.0, (1.85026, 32.35)),  # 30
    (18.103, 8.42, (1.78472, 25.64)),
    (1118.256, 3.259, None),
    (-34.479, 2.0, (1.90366, 31.27)),
    (-96.844, 39.016876, None),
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
