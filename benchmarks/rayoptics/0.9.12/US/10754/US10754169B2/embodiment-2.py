"""US10754169B2/embodiment-2: camera lens, 11 elements, 98 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 98 / 2.06
HALF_FIELD = 12.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (72.817, 4.49, (1.91082, 35.3)),  # 1
    (188.084, 0.15, None),
    (34.437, 9.01, (1.59522, 67.7)),
    (180.663, 4.44, None),
    (223.1, 2.4, (1.738, 32.3)),  # 5
    (25.883, 16.65, None),
    (55.885, 1.2, (1.76182, 26.5)),
    (23.989, 5.86, (1.8515, 40.8)),
    (163.506, 2.5, None),
    (0.0, 1.5, None),  # 10: stop
    (-335.995, 1.0, (1.6398, 34.5)),
    (76.326, 1.92, None),
    (-114.883, 4.37, (1.80809, 22.8)),
    (-25.404, 1.0, (1.673, 38.1)),
    (47.468, 3.5, None),  # 15
    (70.991, 5.64, (1.72916, 54.7)),
    (-35.412, 1.2, (1.84666, 23.8)),
    (-111.302, 8.38, None),
    (97.2, 3.88, (1.84666, 23.8)),
    (-1041.667, 39.99, None),  # 20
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
