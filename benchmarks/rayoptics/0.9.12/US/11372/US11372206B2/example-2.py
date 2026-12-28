"""US11372206B2/example-2: camera lens, 14 elements, 94.82 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 94.82 / 2.92
HALF_FIELD = 12.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (120.877, 4.52, (1.7725, 49.6)),  # 1
    (-109.752, 0.2, None),
    (49.078, 3.96, (1.6968, 55.5)),
    (549.22, 1.14, None),
    (-138.305, 1.2, (1.84666, 23.8)),  # 5
    (73.379, 0.2, None),
    (42.661, 3.75, (1.59522, 67.7)),
    (112.382, 1.65, None),
    (106.128, 1.1, (1.801, 35)),
    (36.169, 2.95, None),  # 10
    (-141.363, 1.1, (1.883, 40.8)),
    (30.61, 3.45, (1.95906, 17.5)),
    (103.569, 21.57, None),
    (0.0, 0.94, None),  # 14: stop
    (140.927, 4.17, (1.6968, 55.5)),  # 15
    (-53.458, 0.2, None),
    (53.875, 6.89, (1.59522, 67.7)),
    (-28.821, 1.1, (1.84666, 23.8)),
    (-63.777, 1.6, None),
    (-66.701, 3.42, (1.84666, 23.8)),  # 20
    (-24.953, 1.1, (1.673, 38.1)),
    (53.309, 35.72, None),
    (-30.14, 1.5, (1.48749, 70.2)),
    (-671.724, 0.2, None),
    (93.67, 4.77, (1.51432, 64.7)),  # 25
    (-130.451, 14.11, None),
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
