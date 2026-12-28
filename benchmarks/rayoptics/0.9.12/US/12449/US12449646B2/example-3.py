"""US12449646B2/example-3: telephoto lens, 17 elements, 131 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 131 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.498, 6.69, (1.92286, 20.9)),  # 1
    (235.625, 0.2, None),
    (60.577, 8.82, (1.497, 81.5)),
    (168.618, 0.55, None),
    (52.534, 9.97, (1.497, 81.5)),  # 5
    (275.648, 3.08, (1.78472, 25.7)),
    (34.757, 2.85, None),
    (46.066, 10.13, (1.497, 81.5)),
    (-139.533, 2.2, (1.8061, 33.3)),
    (-826.909, 3.3, None),  # 10
    (0.0, 3.05, None),  # 11: stop
    (-5044.109, 1.28, (1.59349, 67)),
    (36.577, 22.6, None),
    (99.29, 1.28, (1.94594, 18)),
    (40.678, 4.71, (1.6516, 58.5)),  # 15
    (-208.565, 1.8, None),
    (-235.148, 2.58, (1.94594, 18)),
    (-56.256, 0.95, None),
    (-61.19, 1.16, (2.001, 29.1)),
    (73.431, 2.0, None),  # 20
    (44.132, 8.83, (1.804, 46.5)),
    (-36.777, 1.4, (1.8, 29.8)),
    (62.842, 4.54, None),
    (51.842, 7.88, (1.80518, 25.5)),
    (-72.292, 0.2, None),  # 25
    (-157.559, 1.72, (1.497, 81.5)),
    (38.035, 3.34, None),
    (48.774, 3.41, (1.92286, 20.9)),
    (115.741, 11.05, None),
    (-26.93, 1.64, (1.62299, 58.2)),  # 30
    (-46.796, 13.0, None),
    (0.0, 1.5, (1.51633, 64.1)),
    (0.0, 0.8, None),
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
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[30:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
