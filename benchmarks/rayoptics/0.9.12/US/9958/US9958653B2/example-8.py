"""US9958653B2/example-8: camera lens, 12 elements, 17.53 mm, f/1.42. RayOptics 0.9.12.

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
EPD = 17.53 / 1.42
HALF_FIELD = 36.025

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.0, 1.5, (1.59522, 67.74)),  # 1
    (16.786, 4.17, None),
    (51.357, 1.0, (1.497, 81.61)),
    (19.813, 2.49, None),
    (46.028, 3.31, (2.001, 29.13)),  # 5
    (-55.727, 1.0, (1.43875, 94.93)),
    (39.491, 6.62, None),
    (-25.698, 1.2, (1.80518, 25.42)),
    (27.71, 5.68, (1.497, 81.61)),
    (-24.016, 1.4, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (108.354, 4.48, (2.001, 29.13)),
    (-29.617, 0.4, None),
    (24.807, 6.0, (1.59522, 67.74)),
    (-36.499, 1.2, (1.84666, 23.78)),  # 15
    (62.738, 2.1, None),
    (35.827, 1.2, (1.72903, 54.04)),
    (16.512, 5.5, None),
    (52.67, 4.64, (1.72903, 54.04)),
    (-23.182, 0.4, None),  # 20
    (123.676, 2.84, (1.84666, 23.78)),
    (37.648, 12.71, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.2602e-05, -7.50663e-08, 0.0),
    4: (0.0, -9.81172e-06, -9.11363e-08, 2.46376e-10),
    17: (0.0, -7.48122e-06, -1.48889e-07, 5.33611e-10),
    18: (0.0, 1.01588e-05, -1.82412e-07, 0.0),
    19: (0.0, 2.03136e-05, 2.24409e-08, 1.17085e-10),
    20: (0.0, 3.46499e-05, -5.41179e-08, 4.32985e-10),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
