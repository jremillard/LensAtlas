"""US11307391B2/embodiment-2: telephoto lens, 9 elements, 124.905 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 124.905 / 2.88
HALF_FIELD = 9.765

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (59.935, 6.296, (1.84666, 23.78)),  # 1
    (-925.86, 0.3, None),
    (31.98, 9.463, (1.497, 81.61)),
    (-126.259, 1.0, (1.85478, 24.8)),
    (26.208, 8.484, None),  # 5
    (29.318, 6.757, (1.72916, 54.67)),
    (-266.015, 1.891, None),
    (-312.891, 1.0, (1.834, 37.35)),
    (27.536, 14.255, None),
    (0.0, 1.424, None),  # 10: stop
    (115.105, 4.373, (1.84666, 23.78)),
    (-42.874, 0.3, None),
    (210.096, 1.0, (1.83481, 42.72)),
    (49.131, 16.293, None),
    (-24.308, 1.934, (1.84666, 23.78)),  # 15
    (-55.603, 5.591, None),
    (74.835, 3.505, (1.64769, 33.84)),
    (-396.523, 32.434, None),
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
