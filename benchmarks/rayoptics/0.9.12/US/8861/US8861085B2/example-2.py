"""US8861085B2/example-2: camera lens, 8 elements, 28.49 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 28.49 / 2.86
HALF_FIELD = 37.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (76.313, 3.6, (1.51633, 64.1)),  # 1
    (285.101, 0.1, None),
    (38.374, 1.5, (1.6516, 58.5)),
    (19.3, 6.42, None),
    (261.911, 1.5, (1.58913, 61.1)),  # 5
    (23.197, 10.93, None),
    (26.693, 3.58, (1.83481, 42.7)),
    (-1395.633, 7.14, None),
    (9611.001, 1.79, (1.72916, 54.7)),
    (-124.326, 1.19, None),  # 10
    (0.0, 4.0, None),  # 11: stop
    (-16.832, 3.0, (1.80518, 25.4)),
    (600.919, 1.11, None),
    (172.114, 3.72, (1.755, 52.3)),
    (-21.371, 0.68, None),  # 15
    (-156.061, 2.75, (1.58313, 59.4)),
    (-30.556, 39.66, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -2.13949e-05, -1.04037e-08, -9.66743e-11),
}  # fmt: skip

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
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
