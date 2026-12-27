"""US11092788B2/example-5: camera lens, 10 elements, 16.569 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.569 / 1.83
HALF_FIELD = 29.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.49875, 1.0, (2.001, 29.13)),  # 1
    (15.15187, 4.1, None),
    (-54.61965, 1.0, (1.92286, 18.9)),
    (61.19695, 2.088, None),
    (-103.8684, 5.438, (1.95906, 17.47)),  # 5
    (-42.00037, 0.2, None),
    (30.28736, 4.5, (1.90366, 31.31)),
    (-54.59497, 11.758, None),
    (0.0, 5.437, None),  # 9: stop
    (-11.51107, 1.0, (1.80518, 25.42)),  # 10
    (-133.17872, 1.086, None),
    (-22.18152, 3.0, (1.883, 40.76)),
    (-17.08487, 0.5, None),
    (-547.28017, 3.984, (1.62041, 60.29)),
    (-18.03807, 0.2, None),  # 15
    (50.39011, 0.8, (1.9165, 31.6)),
    (20.21356, 4.638, (1.497, 81.54)),
    (-93.26305, 0.3, None),
    (30.46261, 3.0, (1.7725, 49.6)),
    (427.32099, 10.0, None),  # 20
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 11.567, None),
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
