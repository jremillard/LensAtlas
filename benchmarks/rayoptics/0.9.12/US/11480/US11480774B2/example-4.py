"""US11480774B2/example-4: camera lens, 10 elements, 99.8 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 99.8 / 2.06
HALF_FIELD = 12.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (95.263, 3.83, (1.6516, 58.5)),  # 1
    (649.651, 0.6, None),
    (57.682, 4.08, (1.497, 81.5)),
    (132.836, 17.77, None),
    (42.816, 5.23, (1.497, 81.5)),  # 5
    (1608.281, 2.27, None),
    (-249.792, 1.4, (1.69895, 30.1)),
    (35.205, 9.28, None),
    (0.0, 2.76, None),  # 9: stop
    (1240.892, 1.4, (1.59551, 39.2)),  # 10
    (49.699, 5.11, (1.90043, 37.4)),
    (-136.36, 1.5, None),
    (-81.577, 1.24, (1.72047, 34.7)),
    (53.156, 9.26, None),
    (74.049, 7.7, (1.8061, 33.3)),  # 15
    (-59.784, 18.1, None),
    (-44.83, 1.84, (1.84666, 23.8)),
    (-305.078, 0.5, None),
    (400.0, 2.51, (2.001, 29.1)),
    (-326.852, 21.99, None),  # 20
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
