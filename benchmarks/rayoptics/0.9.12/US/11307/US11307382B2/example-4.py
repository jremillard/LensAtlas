"""US11307382B2/example-4: camera lens, 13 elements, 98.5 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 98.5 / 2.05
HALF_FIELD = 12.39

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.142, 3.99, (1.59349, 67)),  # 1
    (247.758, 0.15, None),
    (38.802, 7.8, (1.497, 81.5)),
    (154.819, 0.15, None),
    (35.816, 4.97, (1.497, 81.5)),  # 5
    (64.596, 8.78, None),
    (149.262, 1.2, (1.73887, 28.1)),
    (24.692, 12.33, None),
    (0.0, 4.0, None),  # 9: stop
    (56.184, 2.27, (1.95772, 31.6)),  # 10
    (205.265, 2.5, None),
    (-182.428, 3.16, (1.92286, 20.9)),
    (-31.805, 1.0, (1.77541, 35.8)),
    (35.974, 2.59, None),
    (38.749, 5.8, (1.8063, 46.3)),  # 15
    (-54.922, 1.6, (1.84697, 23.8)),
    (-113.085, 0.15, None),
    (2339.654, 2.0, (1.61636, 43.1)),
    (22.222, 6.01, (1.51608, 53.6)),
    (89.421, 4.59, None),  # 20
    (-32.428, 1.6, (1.92297, 20.9)),
    (-47.782, 0.15, None),
    (171.14, 2.42, (2.00103, 29.1)),
    (-486.41, 24.986951, None),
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
