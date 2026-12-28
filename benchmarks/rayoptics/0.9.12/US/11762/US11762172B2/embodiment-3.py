"""US11762172B2/embodiment-3: miniature camera lens, 8 elements, 8.961 mm, f/2. RayOptics 0.9.12.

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
EPD = 8.961 / 2
HALF_FIELD = 21.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.876, None),  # 1: stop
    (2.945, 1.1, (1.5444, 55.82)),
    (10.791, 0.085, None),
    (24.78, 0.402, (1.64, 23.54)),
    (-21.793, 0.07, None),  # 5
    (9.384, 0.75, (1.5444, 55.82)),
    (-18.098, 0.07, None),
    (-9.374, 0.428, (1.661, 20.53)),
    (3.635, 0.683, None),
    (11.155, 0.5, (1.64, 23.54)),  # 10
    (464.752, 0.878, None),
    (-6.147, 0.439, (1.661, 20.53)),
    (-4.162, 0.12, None),
    (-10.569, 0.5, (1.5444, 55.82)),
    (17.919, 0.672, None),  # 15
    (6.342, 0.6, (1.5444, 55.82)),
    (4.432, 0.779, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.842, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.44497, -5.3032e-04, 1.2624e-04, 2.0777e-04, -1.7513e-04, 4.7132e-05, -6.9299e-06, 6.9204e-07, -1.8243e-08, -3.7411e-09),
    3: (-77.001, 8.8457e-03, -9.6806e-03, 6.1473e-03, -1.9672e-03, 4.024e-04, -5.2487e-05, 3.7852e-06, -1.1712e-07, -1.8413e-09),
    4: (-1000.0, 2.2188e-02, -1.6201e-02, 1.1658e-02, -4.2476e-03, 9.778e-04, -1.3342e-04, 9.7683e-06, -2.7778e-07, -1.1506e-08),
    5: (-310.78, 1.2119e-02, 2.3402e-03, 7.4556e-04, -7.0993e-04, 2.4009e-04, -2.7147e-05, 3.3112e-06, -5.0204e-07, -4.7753e-08),
    6: (6.2915, -7.1626e-03, 1.3609e-02, -7.7489e-03, 2.7175e-03, -5.7108e-04, 8.5122e-05, -6.5414e-06, -4.1337e-08, -5.406e-08),
    7: (60.369, 1.0716e-02, -9.3409e-03, 4.7617e-03, -1.4315e-03, 3.166e-04, -4.3833e-05, 1.0956e-06, -2.5807e-07, 1.3564e-07),
    8: (-142.37, 1.0717e-02, -1.3573e-02, 9.1301e-03, -3.4069e-03, 6.5406e-04, -3.5645e-05, -1.2435e-05, 2.4858e-06, -5.9839e-08),
    9: (0.24609, 1.1841e-02, -7.7601e-03, 7.1086e-03, -2.1514e-03, 2.1106e-04, 7.2521e-05, -2.7128e-05, 6.6322e-06, -8.5431e-07),
    10: (-27.931, -6.7616e-03, -1.7313e-03, 1.7666e-03, -1.0698e-03, 6.325e-04, -2.0022e-04, 3.4469e-05, -2.4137e-06, -2.6295e-08),
    11: (-1000.0, -5.2509e-03, -2.1686e-03, -7.4829e-04, 5.7735e-04, -2.0964e-04, 6.1125e-05, -1.062e-05, 6.1464e-07, 4.0868e-08),
    12: (0.55187, 7.3585e-03, -1.5329e-03, -3.8264e-04, -1.7531e-03, 1.0545e-03, -3.3458e-04, 4.3058e-05, -6.741e-07, 1.5574e-07),
    13: (-4.2259, -7.9686e-03, 3.1712e-03, -1.6163e-03, -5.7427e-04, 3.5063e-04, -9.5615e-05, 1.5091e-05, -1.3365e-06, 1.452e-07),
    14: (23.51, -2.8374e-02, -1.0748e-03, 3.4706e-03, -2.588e-03, 1.0145e-03, -1.8519e-04, 1.5608e-05, -1.0478e-06, 1.1896e-07),
    15: (-107.76, -2.4475e-02, 7.2781e-03, -4.0067e-03, 1.4576e-03, -2.747e-04, 2.6393e-05, -1.177e-06, 4.2081e-08, -3.2001e-09),
    16: (-73.274, -2.5221e-02, 5.0713e-03, -1.6364e-03, 3.5959e-04, -4.5852e-05, 3.6168e-06, -1.4774e-07, 9.9895e-10, 6.3157e-11),
    17: (-26.98, -2.3002e-02, 3.3092e-03, -7.6732e-04, 1.2106e-04, -1.1943e-05, 7.4272e-07, -3.1974e-08, 6.2673e-10, 4.1189e-11),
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
