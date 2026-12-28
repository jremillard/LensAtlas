"""US7864451B2/example-1: camera lens, 15 elements, 100 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 100 / 2.92
HALF_FIELD = 12.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (131.951, 5.7, (1.72916, 54.7)),  # 1
    (-125.378, 0.15, None),
    (44.495, 5.2, (1.72916, 54.7)),
    (319.495, 1.58, None),
    (-182.557, 1.8, (1.801, 35)),  # 5
    (40.762, 0.78, None),
    (38.343, 5.78, (1.497, 81.5)),
    (-140.691, 1.31, None),
    (-248.519, 1.4, (1.72047, 34.7)),
    (27.422, 4.3, None),  # 10
    (-74.738, 1.31, (1.53172, 48.8)),
    (29.897, 4.4, (1.84666, 23.9)),
    (1984.002, 21.73, None),
    (0.0, 2.14, None),
    (0.0, 3.53, None),  # 15: stop
    (-64.028, 2.12, (1.801, 35)),
    (-49.358, 18.54, None),
    (124.805, 3.85, (1.618, 63.4)),
    (-69.793, 0.48, None),
    (62.29, 5.28, (1.72916, 54.7)),  # 20
    (-58.324, 1.93, (1.84666, 23.9)),
    (177.251, 3.0, None),
    (-252.715, 2.89, (1.84666, 23.9)),
    (-68.669, 1.44, (1.71999, 50.2)),
    (41.129, 6.97, None),  # 25
    (-57.78, 2.41, (1.6134, 44.3)),
    (-162.955, 0.15, None),
    (79.421, 4.4, (1.7432, 49.3)),
    (-134.415, 48.35, None),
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
