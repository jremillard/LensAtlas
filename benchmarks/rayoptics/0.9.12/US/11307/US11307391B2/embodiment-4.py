"""US11307391B2/embodiment-4: telephoto lens, 10 elements, 128.082 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 128.082 / 3.6
HALF_FIELD = 9.474

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.19, 5.198, (1.84666, 23.78)),  # 1
    (156.551, 0.3, None),
    (28.77, 6.06, (1.497, 81.61)),
    (144.391, 1.507, (1.85478, 24.8)),
    (23.089, 6.422, None),  # 5
    (32.425, 6.403, (1.497, 81.61)),
    (-46.56, 1.251, (1.56732, 42.84)),
    (-343.279, 1.798, None),
    (-7457.701, 1.14, (1.8061, 33.27)),
    (56.08, 6.528, None),  # 10
    (0.0, 14.427, None),  # 11: stop
    (150.9, 3.874, (1.72047, 34.71)),
    (-22.839, 1.0, (1.5168, 64.2)),
    (66.523, 15.153, None),
    (-19.546, 1.185, (1.72916, 54.67)),  # 15
    (-55.459, 1.19, None),
    (115.254, 4.725, (1.5168, 64.2)),
    (-51.434, 30.71, None),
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
