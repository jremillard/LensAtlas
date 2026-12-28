"""US7924511B2/example-2: camera lens, 9 elements, 85 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 85 / 1.44
HALF_FIELD = 14.375

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.6722, 11.2, (1.603, 65.47)),  # 1
    (357.8769, 0.1, None),
    (43.3361, 7.6, (1.804, 46.58)),
    (66.3322, 4.42, None),
    (161.8658, 2.3, (1.6727, 32.11)),  # 5
    (28.5061, 10.7, None),
    (0.0, 14.91346, None),  # 7: stop
    (51.3573, 3.6, (1.804, 46.58)),
    (2180.315, 3.3, None),
    (-52.2845, 1.5, (1.60342, 38)),  # 10
    (48.3972, 6.0, None),
    (-43.1588, 1.4, (1.60342, 38)),
    (62.8163, 7.3, (1.804, 46.58)),
    (-41.997, 0.1, None),
    (105.218, 3.4, (1.6968, 55.52)),  # 15
    (-187.318, 2.29346, None),
    (306.5836, 2.0, (1.7725, 49.61)),
    (819.5894, 38.12789, None),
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
