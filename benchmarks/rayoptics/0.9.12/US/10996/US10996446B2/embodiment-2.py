"""US10996446B2/embodiment-2: miniature camera lens, 6 elements, 3.335 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.335 / 2
HALF_FIELD = 41.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.11, None),  # 1: stop
    (1.887, 0.215, (1.671, 19.243)),
    (1.297, 0.086, None),
    (2.103, 0.255, (1.801, 34.967)),
    (4.362, 0.041, None),  # 5
    (2.638, 0.457, (1.545, 55.987)),
    (-50.386, 0.509, None),
    (-6.185, 0.371, (1.535, 56.093)),
    (-2.191, 0.414, None),
    (-0.749, 0.252, (1.671, 19.243)),  # 10
    (-1.086, 0.03, None),
    (2.122, 1.014, (1.8, 42.225)),
    (1.834, 0.747, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.5006, -1.5074e-01, 1.7427e-01, -2.1633e-01, 1.4691e-01, 8.2133e-02, -1.1831e-01, 1.5853e-02),
    3: (-2.689, -1.6164e-01, 2.1027e-01, -6.7202e-02, -3.4949e-01, 1.1378e-01, 6.4296e-01, -4.7071e-01),
    4: (3.291, -1.3142e-01, 1.8456e-01, -2.2326e-01, -8.6966e-02, -2.4112e-02, -1.329e-01, 2.6829e-01),
    5: (-114.23, 1.18e-01, 3.9413e-02, 1.0569e-01, -2.6261e-01, -2.6381e-01, 3.1263e-01, 1.1317e-01),
    6: (5.919, -9.5254e-02, 2.4481e-01, -3.124e-01, -5.4178e-02, 1.1361e-01, 1.083e-01, -1.8147e-01),
    7: (123.91, -7.9987e-02, -2.5888e-02, -4.7378e-02, -4.0224e-03, 3.1609e-03, 8.5622e-02, -1.1346e-01),
    8: (-42.279, -1.1727e-01, -4.9451e-02, -2.8796e-02, -2.2574e-02, 5.7693e-02, 4.4114e-02, -3.0828e-02),
    9: (2.2671, -5.2966e-02, 1.1175e-02, -2.25e-02, -1.2881e-02, 2.867e-02, 2.8951e-02, -1.2793e-02),
    10: (-3.4708, -8.3119e-02, -4.7285e-03, -1.5842e-02, 1.0327e-02, 1.008e-02, -1.2341e-03, -7.1985e-03),
    11: (-2.6553, -2.0123e-02, -1.0293e-02, 8.8199e-03, 3.1646e-03, 1.2078e-03, 6.1076e-04, -3.9624e-04),
    12: (-21.464, -1.0894e-01, 1.7966e-02, 6.8163e-04, 7.7965e-05, -1.6962e-05, -2.688e-05, 3.599e-06),
    13: (-7.3414, -5.2509e-02, 1.1873e-02, -2.083e-03, 1.5818e-04, 1.6034e-06, -8.5124e-07, 1.073e-08),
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
