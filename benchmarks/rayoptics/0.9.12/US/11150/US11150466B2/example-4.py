"""US11150466B2/example-4: telephoto lens, 18 elements, 588 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 588 / 4.12
HALF_FIELD = 2.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (228.503, 15.36, (1.437, 95.1)),  # 1
    (-2577.136, 162.01, None),
    (131.311, 15.04, (1.437, 95.1)),
    (-260.464, 0.0, None),
    (-260.464, 1.6, (1.834, 37.34)),  # 5
    (226.189, 0.25, None),
    (92.135, 10.96, (1.437, 95.1)),
    (385.486, 45.08, None),
    (75.184, 4.17, (1.84666, 23.88)),
    (116.037, 0.15, None),  # 10
    (89.11, 2.0, (1.8042, 46.5)),
    (40.121, 11.55, (1.437, 95.1)),
    (188.425, 7.9, None),
    (0.0, 3.59, None),  # 14: stop
    (357.665, 1.6, (1.59349, 67)),  # 15
    (60.453, 32.67, None),
    (234.16, 1.5, (1.89286, 20.36)),
    (51.127, 4.79, (1.738, 32.26)),
    (-323.381, 1.0, None),
    (77.098, 4.01, (1.80518, 25.46)),  # 20
    (-115.926, 1.3, (1.59349, 67)),
    (42.855, 4.05, None),
    (-103.664, 1.3, (1.816, 46.62)),
    (84.006, 3.91, None),
    (73.632, 2.85, (1.85478, 24.8)),  # 25
    (-4292.626, 44.64, None),
    (81.078, 6.3, (1.66565, 35.64)),
    (-115.382, 1.5, (1.89286, 20.36)),
    (330.497, 21.01, None),
    (-342.026, 2.2, (1.92119, 23.96)),  # 30
    (183.841, 5.54, None),
    (100.062, 4.98, (1.61293, 37)),
    (1575.517, 40.24, None),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
