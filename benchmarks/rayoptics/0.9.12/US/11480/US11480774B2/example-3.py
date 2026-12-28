"""US11480774B2/example-3: camera lens, 12 elements, 82.5 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 82.5 / 2.06
HALF_FIELD = 14.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.246, 5.05, (1.618, 63.4)),  # 1
    (-323.325, 8.35, None),
    (38.289, 4.78, (1.59522, 67.7)),
    (155.41, 1.45, None),
    (-350.261, 1.6, (1.72047, 34.7)),  # 5
    (72.603, 4.54, None),
    (35.545, 1.5, (1.74077, 27.8)),
    (28.338, 5.81, None),
    (0.0, 2.29, None),  # 9: stop
    (261.773, 1.3, (1.76182, 26.5)),  # 10
    (57.934, 3.42, (1.83481, 42.7)),
    (-113.211, 2.29, None),
    (-131.68, 1.15, (1.74077, 27.8)),
    (40.684, 0.57, None),
    (57.027, 2.03, (2.001, 29.1)),  # 15
    (302.963, 2.19, None),
    (-349.896, 2.82, (1.92286, 20.9)),
    (-36.156, 1.0, (1.801, 35)),
    (54.226, 9.74, None),
    (52.403, 8.81, (1.7725, 49.6)),  # 20
    (-64.021, 14.7, None),
    (-37.641, 1.75, (1.84666, 23.8)),
    (-112.295, 14.92, None),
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
