"""US10191253B2/example-1: camera lens, 12 elements, 17.27 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 17.27 / 1.28
HALF_FIELD = 36.455

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (88.39, 1.5, (1.58313, 59.38)),  # 1
    (18.061, 3.03, None),
    (37.369, 5.62, (2.00069, 25.46)),
    (-34.405, 1.0, (1.8061, 40.92)),
    (21.776, 6.79, None),  # 5
    (-13.943, 1.2, (1.80518, 25.42)),
    (104.914, 5.5, (1.72916, 54.68)),
    (-23.818, 0.4, None),
    (-51.466, 3.06, (2.001, 29.13)),
    (-27.493, 0.4, None),  # 10
    (456.546, 3.21, (1.72916, 54.68)),
    (-54.882, 0.6, None),
    (0.0, 0.6, None),  # 13: stop
    (31.746, 6.64, (1.43875, 94.93)),
    (-57.403, 2.6, None),  # 15
    (55.821, 1.2, (1.88202, 37.22)),
    (21.4, 8.9, None),
    (58.597, 7.89, (1.497, 81.61)),
    (-22.104, 0.4, None),
    (53.129, 6.95, (1.6516, 58.55)),  # 20
    (-157.363, 0.4, None),
    (46.04, 1.5, (1.84666, 23.78)),
    (25.0, 13.44, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.39089e-05, -3.51071e-08, 3.62113e-11, 0.0),
    5: (2.001, 9.68258e-06, -1.18998e-08, -7.2454e-10, 0.0),
    16: (0.0, -2.43484e-05, 3.04464e-08, -1.53837e-11, 0.0),
    17: (0.0, -1.81003e-05, 8.2351e-09, -2.70354e-11, 2.00162e-14),
    19: (0.0, 1.70588e-05, -1.01511e-08, 4.76074e-11, 0.0),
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
