"""US11307391B2/embodiment-5: telephoto lens, 9 elements, 143.416 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 143.416 / 2.88
HALF_FIELD = 8.481

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (75.771, 6.069, (1.84666, 23.78)),  # 1
    (492.498, 20.673, None),
    (35.025, 7.641, (1.497, 81.61)),
    (-267.483, 1.745, (1.85478, 24.8)),
    (32.196, 5.806, None),  # 5
    (37.341, 5.426, (1.72916, 54.67)),
    (-1774.625, 1.988, None),
    (-1990.341, 1.0, (1.84666, 23.78)),
    (43.578, 10.096, None),
    (0.0, 17.719, None),  # 10: stop
    (235.202, 3.418, (1.84666, 23.78)),
    (-55.114, 9.714, None),
    (-88.925, 1.0, (1.72916, 54.67)),
    (155.484, 8.186, None),
    (-27.002, 1.0, (1.72916, 54.67)),  # 15
    (-89.394, 0.3, None),
    (225.59, 3.864, (1.72825, 28.32)),
    (-67.719, 31.201, None),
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
