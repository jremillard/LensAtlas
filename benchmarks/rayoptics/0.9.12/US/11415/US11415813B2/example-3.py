"""US11415813B2/example-3: camera lens, 16 elements, 79.99 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 79.99 / 2.9
HALF_FIELD = 15.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (111.015, 3.47, (1.91082, 35.3)),  # 1
    (-609.898, 0.3, None),
    (75.405, 3.19, (1.497, 81.5)),
    (1647.947, 1.6, None),
    (-214.471, 1.49, (2.0033, 28.3)),  # 5
    (41.903, 3.07, None),
    (118.024, 4.99, (1.863, 41.5)),
    (-36.087, 1.48, (1.92286, 18.9)),
    (-74.642, 1.42, None),
    (34.162, 3.38, (1.72916, 54.7)),  # 10
    (144.463, 2.79, None),
    (-234.314, 1.18, (2.001, 29.1)),
    (41.516, 2.84, None),
    (-67.027, 1.0, (1.883, 40.8)),
    (30.423, 4.58, (1.92286, 18.9)),  # 15
    (-103.779, 16.39, None),
    (0.0, 1.49, None),  # 17: stop
    (220.443, 3.71, (1.755, 52.3)),
    (-49.53, 0.2, None),
    (60.975, 6.73, (1.67, 57.3)),  # 20
    (-21.397, 1.2, (1.75211, 25.1)),
    (-61.158, 1.79, None),
    (-52.086, 4.12, (2.00069, 25.5)),
    (-22.361, 1.1, (1.741, 52.6)),
    (72.458, 26.93, None),  # 25
    (-18.785, 1.5, (1.92286, 18.9)),
    (-268.678, 0.79, None),
    (192.811, 7.45, (1.7725, 49.6)),
    (-32.183, 13.72, None),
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
