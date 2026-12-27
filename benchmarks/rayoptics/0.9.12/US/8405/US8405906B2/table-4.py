"""US8405906B2/table-4: camera lens, 19 elements, 71.4 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 71.4 / 2.9
HALF_FIELD = 17.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (134.3991, 2.0, (1.85026, 32.35)),  # 1
    (69.5163, 10.0, (1.49782, 82.52)),
    (1018.552, 0.1, None),
    (78.6963, 8.0, (1.49782, 82.52)),
    (724.9624, 0.1, None),  # 5
    (99.2266, 6.0, (1.603001, 65.46)),
    (578.6701, 2.0, None),
    (265.58, 1.8, (1.834, 37.16)),
    (33.0667, 9.019, None),
    (-67.3753, 1.8, (1.49782, 82.52)),  # 10
    (40.5532, 6.0, (1.84666, 23.78)),
    (1668.2091, 4.293, None),
    (-48.6403, 1.8, (1.618, 63.37)),
    (-792.4848, 29.477, None),
    (-14921.701, 4.0, (1.76684, 46.8)),  # 15
    (-88.3869, 0.1, None),
    (102.6474, 8.0, (1.49782, 82.52)),
    (-61.2775, 2.0, (1.85026, 32.35)),
    (-200.0915, 18.951, None),
    (0.0, 1.0, None),  # 20: stop
    (60.0, 2.0, (1.85026, 32.35)),
    (45.3031, 8.0, (1.49782, 82.52)),
    (1316.1848, 35.0, None),
    (-149.1501, 4.0, (1.834, 37.16)),
    (-45.8221, 1.5, (1.603001, 65.46)),  # 25
    (65.4819, 5.0, None),
    (124.1362, 2.0, (1.85026, 32.35)),
    (50.939, 7.0, (1.49782, 82.52)),
    (-97.6523, 0.1, None),
    (46.699, 7.0, (1.49782, 82.52)),  # 30
    (-298.0953, 16.171, None),
    (-58.0666, 2.0, (1.696797, 55.52)),
    (-127.9529, 52.968558, None),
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
