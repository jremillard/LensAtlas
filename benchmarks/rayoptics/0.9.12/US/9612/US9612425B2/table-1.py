"""US9612425B2/table-1: camera lens, 15 elements, 8.252 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 8.252 / 1.44
HALF_FIELD = 34.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.21169, 2.02, (1.83481, 42.71)),  # 1
    (25.3815, 5.87, None),
    (71.17674, 1.91, (1.804, 46.57)),
    (33.7861, 4.15, None),
    (0.0, 1.81, (1.8061, 40.92)),  # 5
    (67.24063, 5.0, None),
    (-59.16379, 4.29, (1.8044, 39.59)),
    (-32.05528, 7.87, None),
    (-255.60099, 1.71, (1.497, 81.54)),
    (33.10749, 5.17, None),  # 10
    (606.15871, 9.06, (1.54814, 45.79)),
    (-15.975, 1.51, (1.497, 81.54)),
    (-59.19645, 31.51, None),
    (-35.76696, 1.5, (1.83481, 42.71)),
    (20.66, 6.18, (1.6727, 32.1)),  # 15
    (-43.39848, 4.51, None),
    (0.0, 22.7, None),  # 17: stop
    (95.57082, 6.98, (1.48749, 70.23)),
    (-39.89468, 0.51, None),
    (972.70363, 1.9, (1.883, 40.76)),  # 20
    (34.685, 6.83, (1.497, 81.54)),
    (-112.04784, 0.5, None),
    (69.69803, 1.9, (1.883, 40.76)),
    (38.24, 6.0, (1.497, 81.54)),
    (-121.26988, 0.12, None),  # 25
    (36.51943, 5.92, (1.497, 81.54)),
    (-174.02247, 5.0, None),
    (0.0, 33.0, (1.60859, 46.44)),
    (0.0, 13.2, (1.5168, 64.17)),
    (0.0, 5.535, None),  # 30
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
