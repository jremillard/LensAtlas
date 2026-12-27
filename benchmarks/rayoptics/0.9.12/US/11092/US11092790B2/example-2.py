"""US11092790B2/example-2: camera lens, 8 elements, 34.791 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 34.791 / 1.85
HALF_FIELD = 15.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.30317, 4.66, (1.85151, 40.73)),  # 1
    (56.934, 0.19, None),
    (20.46031, 6.45, (1.618, 63.4)),
    (-63.24, 1.42, (1.57501, 41.51)),
    (10.21454, 7.52, None),  # 5
    (0.0, 5.75, None),  # 6: stop
    (-11.17117, 2.77, (1.72342, 38.02)),
    (35.987, 6.0, (1.80401, 46.57)),
    (-17.07431, 0.2, None),
    (0.0, 4.86, (1.83481, 42.73)),  # 10
    (-41.60967, 0.2, None),
    (62.73342, 5.13, (1.497, 81.59)),
    (-19.735, 5.27, (1.74001, 28.29)),
    (-40.51807, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 15
    (0.0, 10.664, None),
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
