"""US12782696B2/example-3: camera lens, 7 elements, 15.38 mm, f/1.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 15.38 / 1.62
HALF_FIELD = 17.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.9283, 2.0, (1.8042, 46.5)),  # 1
    (37.4558, 0.2, None),
    (14.8826, 1.56, (1.801, 49.35)),
    (25.9267, 1.6, None),
    (-74.7966, 0.6, (1.66083, 25.44)),  # 5
    (9.0588, 1.09, None),
    (0.0, 4.823, None),  # 7: stop
    (11.8228, 3.698, (1.84796, 42.67)),
    (-95.0613, 3.03, None),
    (18.2705, 3.99, (1.74443, 49.26)),  # 10
    (-6.8304, 1.0, (1.85451, 25.15)),
    (-40.6708, 1.541, None),
    (-8.52, 0.6, (1.71048, 32.52)),
    (1001.8088, 0.38, None),
    (0.0, 0.5, (1.56883, 56.04)),  # 15
    (0.0, 1.0, None),
    (0.0, 0.5, (1.56883, 56.04)),
    (0.0, 0.112, None),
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
