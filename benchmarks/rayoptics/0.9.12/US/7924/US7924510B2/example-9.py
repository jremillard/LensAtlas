"""US7924510B2/example-9: camera lens, 6 elements, 5.72 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.72 / 2
HALF_FIELD = 27.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-15.8322, 0.68, (1.835, 42.7)),  # 1
    (7.3822, 3.25, None),
    (125.1573, 2.09, (1.835, 42.7)),
    (-10.5395, 0.17, None),
    (6.5127, 3.51, (1.773, 49.6)),  # 5
    (-41.8796, 1.03, None),
    (0.0, 0.72, None),  # 7: stop
    (-8.0951, 0.6, (2.144, 17.8)),
    (8.0951, 0.57, None),
    (-78.036, 2.5, (1.834, 37.2)),  # 10
    (-6.7242, 0.1, None),
    (9.1594, 2.44, (1.755, 52.3)),
    (-33.119, 5.177122, None),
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
