"""US12782696B2/example-4: camera lens, 7 elements, 15.361 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 15.361 / 1.65
HALF_FIELD = 17.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.0621, 1.533, (1.8042, 46.5)),  # 1
    (-1655.6058, 0.22, None),
    (11.1051, 1.897, (1.7725, 49.62)),
    (33.3982, 2.069, None),
    (-88.8186, 0.6, (1.69895, 30.05)),  # 5
    (8.6361, 1.108, None),
    (0.0, 5.017, None),  # 7: stop
    (11.5135, 3.987, (1.618, 63.39)),
    (-32.7094, 0.22, None),
    (23.7072, 5.0, (1.881, 40.14)),  # 10
    (-10.3589, 1.794, (1.75211, 25.05)),
    (-840.8044, 1.583, None),
    (-7.4582, 0.6, (1.5927, 35.45)),
    (-152.2476, 0.3, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 15
    (0.0, 1.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.607, None),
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
