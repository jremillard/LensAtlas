"""US11372206B2/example-1: camera lens, 15 elements, 84.92 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 84.92 / 2.92
HALF_FIELD = 14.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (119.769, 4.95, (1.59522, 67.7)),  # 1
    (-78.387, 0.2, None),
    (42.021, 3.75, (1.6968, 55.5)),
    (261.454, 1.33, None),
    (-96.584, 1.2, (1.92286, 18.9)),  # 5
    (415.073, 1.6, None),
    (261.175, 1.0, (1.69895, 30.1)),
    (37.911, 0.26, None),
    (41.132, 3.54, (1.83481, 42.7)),
    (-1723.422, 1.6, None),  # 10
    (-1684.155, 1.0, (2.001, 29.1)),
    (35.839, 2.62, None),
    (-91.834, 1.0, (1.883, 40.8)),
    (30.951, 3.81, (1.95906, 17.5)),
    (-3300.626, 18.19, None),  # 15
    (0.0, 0.72, None),  # 16: stop
    (110.584, 4.65, (1.7725, 49.6)),
    (-50.295, 0.2, None),
    (55.762, 7.23, (1.603, 65.4)),
    (-27.411, 1.1, (1.84666, 23.8)),  # 20
    (-51.442, 1.6, None),
    (-47.643, 3.03, (2.00069, 25.5)),
    (-26.469, 1.1, (1.68414, 46.5)),
    (77.082, 31.78, None),
    (-26.369, 1.5, (1.92119, 24)),  # 25
    (-956.338, 1.23, None),
    (72.751, 7.94, (1.51633, 64.1)),
    (-50.417, 10.6, None),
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
