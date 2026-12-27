"""US11092788B2/example-6: camera lens, 11 elements, 16.125 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 16.125 / 1.83
HALF_FIELD = 30.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.73167, 1.0, (2.001, 29.13)),  # 1
    (14.49563, 3.746, None),
    (-444.18784, 1.0, (1.92286, 18.9)),
    (22.27688, 2.898, None),
    (-68.22033, 1.0, (1.84666, 23.78)),  # 5
    (41.16228, 4.784, (1.95906, 17.47)),
    (-63.84512, 0.2, None),
    (30.29153, 4.5, (1.90366, 31.34)),
    (-44.872, 12.577, None),
    (0.0, 5.585, None),  # 10
    (-10.86889, 1.0, (1.7847, 26.29)),  # 11: stop
    (-2227.17791, 0.895, None),
    (-39.58728, 3.0, (1.72916, 54.68)),
    (-16.88509, 0.5, None),
    (293.7604, 4.17, (1.6516, 58.55)),  # 15
    (-18.63663, 0.2, None),
    (72.55738, 0.8, (1.90043, 37.37)),
    (21.44585, 4.909, (1.497, 81.54)),
    (-52.38429, 0.3, None),
    (27.6869, 3.0, (1.7859, 44.2)),  # 20
    (77.72216, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 11.568, None),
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
