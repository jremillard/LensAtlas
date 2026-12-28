"""US10754169B2/embodiment-3: camera lens, 12 elements, 84 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 84 / 1.86
HALF_FIELD = 14.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.298, 4.52, (1.8515, 40.8)),  # 1
    (114.641, 0.15, None),
    (48.128, 8.4, (1.59522, 67.7)),
    (563.894, 0.15, None),
    (44.062, 2.99, (1.83481, 42.7)),  # 5
    (51.161, 3.3, None),
    (671.489, 1.8, (1.6398, 34.5)),
    (27.804, 15.15, None),
    (66.262, 1.2, (1.72825, 28.5)),
    (23.192, 6.44, (1.8515, 40.8)),  # 10
    (266.131, 2.5, None),
    (0.0, 1.5, None),  # 12: stop
    (97.709, 1.0, (1.51742, 52.4)),
    (31.177, 4.35, None),
    (-44.176, 4.6, (1.80809, 22.8)),  # 15
    (-21.698, 1.0, (1.62004, 36.3)),
    (81.987, 2.73, None),
    (70.211, 8.51, (1.72916, 54.7)),
    (-25.271, 1.2, (1.90366, 31.3)),
    (-65.965, 4.44, None),  # 20
    (87.994, 4.2, (1.8515, 40.8)),
    (-1041.667, 37.99, None),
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
