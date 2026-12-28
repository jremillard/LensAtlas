"""US10746974B2/embodiment-3: telephoto lens, 16 elements, 392 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 392 / 2.9
HALF_FIELD = 3.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (148.621, 17.1, (1.497, 81.54)),  # 1
    (1138.319, 123.64, None),
    (109.632, 14.66, (1.437, 95.1)),
    (-189.75, 0.17, None),
    (-182.545, 1.5, (1.8061, 33.27)),  # 5
    (119.511, 2.32, None),
    (111.412, 7.7, (1.437, 95.1)),
    (0.0, 16.58, None),
    (68.556, 5.05, (1.89286, 20.36)),
    (121.351, 1.66, None),  # 10
    (68.864, 2.0, (1.834, 37.16)),
    (39.664, 10.51, (1.437, 95.1)),
    (133.146, 6.92, None),
    (0.0, 5.0, None),  # 14: stop
    (-523.636, 1.6, (1.618, 63.4)),  # 15
    (63.654, 37.38, None),
    (122.478, 1.4, (1.89286, 20.36)),
    (76.313, 6.79, (1.51742, 52.43)),
    (-91.427, 1.0, None),
    (96.309, 4.44, (1.8061, 33.27)),  # 20
    (-140.978, 1.2, (1.53775, 74.7)),
    (37.054, 5.21, None),
    (-94.207, 1.2, (1.72916, 54.68)),
    (70.291, 3.83, None),
    (150.127, 5.11, (1.65412, 39.68)),  # 25
    (-379.585, 6.25, None),
    (66.985, 9.67, (1.72047, 34.71)),
    (-75.079, 1.5, (1.8081, 22.76)),
    (38384.468, 3.0, None),
    (0.0, 2.2, (1.51633, 64.14)),  # 30
    (0.0, 65.42, None),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
