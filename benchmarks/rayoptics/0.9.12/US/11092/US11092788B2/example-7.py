"""US11092788B2/example-7: camera lens, 11 elements, 16.127 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 16.127 / 1.84
HALF_FIELD = 30.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.97293, 1.0, (2.001, 29.13)),  # 1
    (14.02973, 3.905, None),
    (-148.00786, 1.0, (1.92286, 18.9)),
    (24.08655, 2.651, None),
    (-68.5957, 1.0, (1.90366, 31.31)),  # 5
    (44.52832, 4.479, (1.95906, 17.47)),
    (-51.91903, 0.2, None),
    (30.32147, 4.5, (1.883, 40.76)),
    (-42.27466, 12.499, None),
    (0.0, 5.505, None),  # 10
    (-11.38487, 1.0, (1.7552, 27.51)),  # 11: stop
    (-312.6968, 1.122, None),
    (-29.29837, 3.0, (1.755, 52.32)),
    (-17.66877, 0.5, None),
    (327.34593, 3.975, (1.71299, 53.87)),  # 15
    (-20.35729, 0.2, None),
    (65.83732, 0.8, (1.90525, 35.04)),
    (20.26902, 4.96, (1.497, 81.54)),
    (-57.19295, 0.3, None),
    (27.01366, 3.0, (1.6968, 55.53)),  # 20
    (120.28671, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 11.571, None),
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
