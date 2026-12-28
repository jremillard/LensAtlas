"""US11106008B2/embodiment-2: miniature camera lens, 7 elements, 4.1 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 4.1 / 1.6
HALF_FIELD = 39.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3, None),  # 1: stop
    (2.038, 0.481, (1.5473, 55.81)),
    (4.076, 0.107, None),
    (5.951, 0.496, (1.5473, 55.81)),
    (-8.372, 0.072, None),  # 5
    (5.886, 0.225, (1.6464, 23.54)),
    (2.207, 0.303, None),
    (5.822, 0.448, (1.5473, 55.81)),
    (-13.802, 0.277, None),
    (-1.553, 0.38, (1.6464, 23.54)),  # 10
    (-1.707, 0.07, None),
    (2.021, 0.505, (1.5473, 55.81)),
    (2.821, 0.618, None),
    (12.562, 0.367, (1.8099, 40.89)),
    (2.732, 0.559, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.143, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.12909, -1.8474e-02, 2.1591e-02, -7.7325e-02, 9.7219e-02, -7.1543e-02, 2.177e-02, 5.3088e-04, -8.4231e-04, -8.941e-05),
    3: (6.8737, -7.0714e-02, -2.1248e-02, -3.647e-05, 5.7032e-03, 1.5956e-03, 1.3171e-05, -1.3806e-04, -5.0167e-05, -8.0407e-05),
    4: (9.5419, -5.1763e-02, -1.8834e-02, 2.8341e-02, -2.3242e-02, 2.6177e-02, -5.4996e-03, -5.8717e-03, 3.2783e-03, -6.1607e-04),
    5: (-416.46, -5.8278e-02, 9.931e-02, -1.5885e-01, 1.2165e-01, -4.9025e-02, 9.2176e-03, -8.2086e-04, 4.2277e-04, -1.8178e-04),
    6: (19.621, -1.1617e-01, 1.601e-01, -3.0969e-01, 2.904e-01, -1.4417e-01, 2.3251e-02, 1.9703e-02, -1.3637e-02, 2.4453e-03),
    7: (1.6962, -1.6702e-01, 2.3871e-01, -4.2153e-01, 4.7933e-01, -3.4765e-01, 1.4942e-01, -2.9109e-02, 2.4119e-04, -5.6306e-05),
    8: (5.532, -5.4171e-02, 2.0999e-02, -1.5626e-02, 1.5611e-02, -2.0075e-02, 5.7128e-03, 3.1433e-03, 1.0616e-03, -1.1247e-03),
    9: (-565.75, -8.7547e-02, 6.1184e-02, -6.9692e-02, 3.1107e-02, 1.5676e-02, -1.5302e-02, 3.7438e-03, -6.5842e-04, 1.9221e-04),
    10: (-1.5781, 8.3841e-02, -3.0983e-02, -8.0974e-02, 1.367e-01, -6.5257e-02, 9.6324e-03, -1.9025e-04, 2.6142e-04, -5.7895e-05),
    11: (-0.23177, 7.951e-02, -7.3764e-02, 7.4116e-02, -3.5961e-02, 1.2581e-02, -1.7613e-03, -1.4473e-04, -1.4102e-04, 5.5936e-05),
    12: (-5.1181, 1.3824e-02, -7.9927e-02, 6.0635e-02, -3.1502e-02, 6.9874e-03, -1.9489e-04, -1.5431e-05, -3.7215e-05, 5.8381e-06),
    13: (-9.3172, 3.9852e-02, -3.8255e-02, 9.1054e-03, -6.7228e-04, -1.3059e-05, -6.0852e-06, 3.4198e-07, 1.4158e-07, -1.6115e-08),
    14: (24.745, -1.7059e-01, 7.5414e-02, -1.5055e-02, 1.4003e-03, -3.9216e-05, -4.3072e-06, 2.5872e-07, -4.5192e-09, -3.2948e-09),
    15: (-0.31814, -1.849e-01, 8.3267e-02, -2.7519e-02, 6.0739e-03, -8.3224e-04, 6.5342e-05, -2.7876e-06, 7.9004e-08, -2.4956e-09),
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
