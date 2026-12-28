"""US10520706B2/embodiment-2: miniature camera lens, 6 elements, 3.801 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.801 / 2.1
HALF_FIELD = 38.085

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.1431, 0.23, (1.6713, 19.24)),
    (1.7526, 0.151, None),
    (1.8637, 0.597, (1.5445, 55.99)),
    (-13.4349, 0.42, None),  # 5
    (-122.4588, 0.295, (1.6713, 19.24)),
    (7.9077, 0.337, None),
    (-2.7637, 0.908, (1.5449, 55.93)),
    (-1.291, 0.03, None),
    (5.8643, 0.218, (1.804, 46.57)),  # 10
    (17.3884, 0.437, None),
    (-6.9127, 0.478, (1.5352, 56.09)),
    (1.573, 0.397, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.2145, -6.0911e-02, 2.0299e-02, -4.5845e-02, -1.0078e-01, 2.626e-01, -2.085e-01, 5.6478e-02),
    3: (-5.4446, -2.4316e-02, 2.6957e-02, -2.5222e-01, 3.9402e-01, -3.3959e-01, 1.8891e-01, -5.1632e-02),
    4: (-4.3153, 4.3702e-02, 1.7159e-02, -8.5364e-02, 1.1682e-01, -9.0889e-02, 3.768e-02, -1.5499e-03),
    5: (67.867, -5.9204e-02, 8.8941e-03, 6.3498e-02, -2.1521e-01, 3.2222e-01, -2.4564e-01, 7.9317e-02),
    6: (-99.451, -2.2825e-01, 1.7489e-03, 2.9735e-02, 1.5096e-02, 2.638e-02, -2.1225e-02, -1.0883e-03),
    7: (-45.56, -1.4019e-01, -6.7294e-04, 1.6355e-02, 9.4149e-03, 4.1603e-03, -3.9574e-03, 4.3202e-05),
    8: (3.397, 5.667e-02, -8.4461e-02, 1.8267e-02, 1.4552e-04, -1.1692e-02, 4.3925e-03, 3.63e-03),
    9: (-2.5562, -8.5678e-02, 2.6492e-02, -7.2059e-03, -1.4349e-03, -3.9376e-04, -9.3773e-05, 3.8419e-04),
    10: (4.3542, -4.5645e-02, 9.0366e-03, -3.0071e-03, -7.3864e-04, 5.1833e-05, 8.5565e-05, -7.975e-06),
    11: (71.221, 1.7517e-02, -9.1338e-03, -5.6901e-04, 1.2027e-04, -5.2472e-06, -5.3685e-07, 1.7741e-06),
    12: (-1.7874, -3.5356e-03, 2.6079e-03, 2.7996e-04, -1.8467e-04, -3.5233e-05, -5.1888e-07, 1.7709e-06),
    13: (-5.8263, -3.8442e-02, 9.5716e-03, -1.6148e-03, 8.1301e-05, 5.2383e-06, -5.6154e-08, -6.6513e-08),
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
