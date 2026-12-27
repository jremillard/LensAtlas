"""US8498065B2/example-4: camera lens, 8 elements, 51.63 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.63 / 1.25
HALF_FIELD = 23.33

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.574, 5.5, (1.90366, 31.31)),  # 1
    (206.0906, 0.2, None),
    (29.5832, 6.0, (2.0033, 28.27)),
    (38.8499, 2.0, None),
    (41.1771, 2.0, (1.92286, 18.9)),  # 5
    (19.7787, 9.5, None),
    (0.0, 9.2, None),  # 7: stop
    (-19.4166, 2.0, (1.805181, 25.42)),
    (3374.4434, 7.0, (1.804, 46.57)),
    (-36.6779, 0.2, None),  # 10
    (-56.5118, 4.0, (1.882997, 40.76)),
    (-42.4595, 0.1, None),
    (-143.9382, 5.0, (1.834807, 42.71)),
    (-44.3487, 0.3, None),
    (103.1998, 4.0, (1.754999, 52.32)),  # 15
    (-161.9377, 37.937593, None),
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
