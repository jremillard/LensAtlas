"""US11353689B2/embodiment-5: camera lens, 14 elements, 80.54 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 80.54 / 1.85
HALF_FIELD = 19.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (88.641, 4.087, (1.90525, 35.04)),  # 1
    (137.907, 1.5, None),
    (57.904, 7.5, (1.883, 40.76)),
    (102.502, 0.4, None),
    (36.069, 7.571, (1.53775, 74.7)),  # 5
    (205.098, 3.5, (1.738, 32.33)),
    (27.383, 6.347, None),
    (500.0, 12.5, (1.53775, 74.7)),
    (-43.999, 3.5, (1.717, 47.93)),
    (-117.867, 1.214, None),  # 10
    (0.0, 3.605, None),  # 11: stop
    (-56.006, 1.5, (1.54072, 47.23)),
    (96.005, 9.5, (1.8515, 40.78)),
    (-62.793, 1.709, None),
    (-64.876, 3.0, (1.69895, 30.13)),  # 15
    (1152.249, 9.137, (1.883, 40.76)),
    (-144.453, 0.903, None),
    (-469.509, 4.01, (1.618, 63.33)),
    (-84.297, 1.488, None),
    (148.263, 8.841, (1.883, 40.76)),  # 20
    (-36.343, 2.358, (1.62004, 36.26)),
    (117.961, 7.195, None),
    (-35.0, 2.5, (1.54072, 47.23)),
    (-112.159, 18.7, None),
    (0.0, 1.8, (1.5168, 64.2)),  # 25
    (0.0, 0.5, None),
    (0.0, 0.046307, None),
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
