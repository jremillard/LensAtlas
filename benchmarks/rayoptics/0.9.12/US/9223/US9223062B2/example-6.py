"""US9223062B2/example-6: miniature camera lens, 4 elements, 2.83 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.83 / 2.07
HALF_FIELD = 38.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.563, 0.605, (1.5346, 56.16)),
    (-8.93, 0.151, None),
    (-7.948, 0.302, (1.6349, 23.97)),
    (5.952, 0.454, None),  # 5
    (-2.016, 0.579, (1.5346, 56.16)),
    (-0.779, 0.03, None),
    (2.79, 0.561, (1.5346, 56.16)),
    (0.766, 0.4, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.515, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.6856, -6.38e-02, 2.866e-01, -1.437e+00, 2.805e+00, -3.18e+00, 1.125e+00, 0.0),
    3: (0.0, -1.748e-01, -3.185e-01, 6.212e-01, -1.198e+00, 1.61e+00, -9.787e-01, 0.0),
    4: (0.0, -1.496e-01, -1.797e-01, 3.008e-02, 1.03e+00, -6.575e-01, -8.697e-02, 0.0),
    5: (-16.75, 7.795e-02, -2.064e-01, 3.906e-01, -2.371e-01, -1.852e-02, 1.715e-01, 0.0),
    6: (0.0, 9.035e-02, -1.247e-01, -1.449e-01, 2.789e-01, -2.116e-01, -3.118e-02, 0.0),
    7: (-0.5822, 4.909e-01, -6.34e-01, 8.313e-01, -5.957e-01, 2.12e-01, 5.078e-03, 0.0),
    8: (0.0, -2.338e-01, 1.072e-01, -1.605e-02, -1.779e-03, 6.111e-04, 4.171e-06, -7.167e-06),
    9: (-4.97, -1.114e-01, 5.741e-02, -2.184e-02, 4.516e-03, -2.749e-04, -5.087e-05, 6.625e-06),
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
