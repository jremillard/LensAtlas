"""US8941921B2/example-3: telephoto lens, 16 elements, 132.3 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 132.3 / 1.8
HALF_FIELD = 9.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (99.8339, 11.0, (1.603001, 65.46)),  # 1
    (-592.6523, 0.2, None),
    (84.1919, 13.0, (1.49782, 82.51)),
    (-203.6824, 3.0, (1.6727, 32.11)),
    (331.1476, 0.2, None),  # 5
    (59.7075, 3.0, (1.834807, 42.72)),
    (32.0183, 14.0, (1.618, 63.37)),
    (129.9551, 5.19, None),
    (-417.2325, 2.5, (1.804, 46.57)),
    (74.2498, 1.659, None),  # 10
    (141.2688, 5.0, (1.84666, 23.78)),
    (-201.1402, 2.0, (1.603001, 65.46)),
    (42.5251, 17.021, None),
    (0.0, 2.0, None),  # 14: stop
    (156.9902, 1.8, (1.90366, 31.27)),  # 15
    (30.0, 8.0, (1.816, 46.62)),
    (-234.0935, 2.0, None),
    (403.6661, 5.0, (2.00069, 25.45)),
    (-56.0817, 1.5, (1.548141, 45.79)),
    (34.7886, 6.892, None),  # 20
    (-37.108, 1.5, (1.548141, 45.79)),
    (-545.2217, 7.499, None),
    (97.2472, 6.0, (1.603001, 65.46)),
    (-48.6236, 0.1, None),
    (74.0949, 8.0, (1.49782, 82.51)),  # 25
    (-40.5063, 2.0, (1.61293, 36.96)),
    (-788.8992, 42.437936, None),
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
