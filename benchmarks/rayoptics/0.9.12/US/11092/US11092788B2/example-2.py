"""US11092788B2/example-2: camera lens, 11 elements, 12.371 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 12.371 / 1.85
HALF_FIELD = 39.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.41445, 2.42, (2.001, 29.13)),  # 1
    (10.76445, 5.34, None),
    (0.0, 1.17, (1.6228, 56.91)),
    (16.39544, 4.23, None),
    (0.0, 6.22, (1.72825, 28.31)),  # 5
    (-26.19033, 0.2, None),
    (42.58435, 3.82, (1.92287, 18.9)),
    (0.0, 1.35, None),
    (-35.83706, 1.91, (1.90366, 31.42)),
    (33.35, 4.73, (1.713, 53.87)),  # 10
    (-17.36773, 6.6, None),
    (0.0, 4.75, None),  # 12: stop
    (-14.93706, 1.23, (1.84667, 23.79)),
    (0.0, 0.5, None),
    (-52.58636, 4.41, (1.83481, 42.73)),  # 15
    (-19.12775, 1.91, None),
    (87.44098, 1.08, (1.84667, 23.79)),
    (27.167, 5.08, (1.497, 81.59)),
    (-27.167, 0.36, None),
    (42.67084, 3.78, (1.85151, 40.73)),  # 20
    (-88.73563, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 11.26, None),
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
