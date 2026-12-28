"""US12782696B2/example-1: camera lens, 6 elements, 18.441 mm, f/1.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 18.441 / 1.98
HALF_FIELD = 13.604

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.8115, 1.163, (1.7625, 51.9)),  # 1
    (34.7231, 0.1, None),
    (9.3481, 1.41, (1.497, 81.61)),
    (22.7879, 0.17, None),
    (6.771, 1.688, (1.497, 81.61)),  # 5
    (18.0838, 0.657, None),
    (34.5707, 0.49, (1.90366, 31.31)),
    (4.548, 1.666, None),
    (0.0, 4.115, None),  # 9: stop
    (14.2002, 2.24, (1.75666, 43.3)),  # 10
    (-9.6258, 2.195, None),
    (-7.7717, 0.52, (1.8061, 33.27)),
    (-63.4644, 2.641, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 1.006, None),  # 15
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
