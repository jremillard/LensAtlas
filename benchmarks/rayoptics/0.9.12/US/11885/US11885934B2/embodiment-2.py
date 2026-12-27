"""US11885934B2/embodiment-2: miniature camera lens, 9 elements, 5.256 mm, f/1.58. RayOptics
0.9.12.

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
EPD = 5.256 / 1.58
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.663, None),  # 1: stop
    (2.359, 0.677, (1.5444, 55.82)),
    (3.156, 0.07, None),
    (2.74, 0.364, (1.5444, 55.82)),
    (7.004, 0.028, None),  # 5
    (6.036, 0.24, (1.67, 19.39)),
    (3.886, 0.444, None),
    (15.067, 0.23, (1.67, 19.39)),
    (11.077, 0.114, None),
    (-18.639, 0.613, (1.5444, 55.82)),  # 10
    (-3.235, 0.04, None),
    (-4.734, 0.23, (1.67, 19.39)),
    (-8.273, 0.446, None),
    (3.993, 0.408, (1.67, 19.39)),
    (4.891, 0.706, None),  # 15
    (24.841, 0.837, (1.5444, 55.82)),
    (-15.761, 0.084, None),
    (-32.898, 0.39, (1.5444, 55.82)),
    (2.413, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.177, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.58795, 5.1853e-03, -1.455e-03, 5.1739e-03, -6.1877e-03, 4.5745e-03, -2.1012e-03, 5.7883e-04, -8.6192e-05, 5.1664e-06),
    3: (-14.898, 1.4778e-02, -3.5508e-02, 2.6545e-02, -1.9468e-02, 1.6871e-02, -1.0541e-02, 3.908e-03, -7.8105e-04, 6.5188e-05),
    4: (-7.7366, 2.934e-03, -2.3364e-02, 1.1531e-02, -2.1473e-02, 3.5922e-02, -2.7927e-02, 1.1393e-02, -2.4143e-03, 2.109e-04),
    5: (-12.505, -6.0828e-02, 1.0612e-01, -1.3625e-01, 1.1806e-01, -6.4827e-02, 1.9673e-02, -1.7153e-03, -6.1131e-04, 1.273e-04),
    6: (10.251, -7.5288e-02, 1.1648e-01, -1.331e-01, 1.1542e-01, -7.4471e-02, 3.2374e-02, -8.1951e-03, 9.7641e-04, -3.0343e-05),
    7: (5.501, -2.7602e-02, 3.0203e-02, -4.1948e-02, 5.0517e-02, -5.8387e-02, 4.9168e-02, -2.5842e-02, 7.5841e-03, -9.5428e-04),
    8: (-34.71, -3.9093e-02, 3.3076e-03, -3.0597e-02, 3.3951e-02, -2.5632e-02, 1.0414e-02, -1.3926e-03, -9.3797e-05, 1.037e-05),
    9: (1.4077, -3.8982e-02, 1.6627e-02, -4.6868e-02, 5.454e-02, -4.7712e-02, 2.9476e-02, -1.1069e-02, 2.2839e-03, -1.997e-04),
    10: (130.08, -2.9347e-02, 1.9663e-02, -2.0815e-02, 1.0777e-02, -3.0556e-03, 3.8852e-03, -3.1981e-03, 1.0048e-03, -1.045e-04),
    11: (2.1236, -1.2188e-02, 7.4392e-03, -2.3149e-02, 2.5079e-02, -5.9869e-03, -4.0273e-03, 2.8928e-03, -7.0725e-04, 6.5062e-05),
    12: (5.711, 2.7018e-02, -1.8096e-02, -1.8149e-02, 3.1855e-02, -1.3781e-02, -7.1895e-04, 2.2848e-03, -6.4827e-04, 5.931e-05),
    13: (-117.98, -1.6924e-02, -5.1082e-03, -5.8487e-03, 7.2501e-03, -1.444e-03, -1.2128e-03, 7.5149e-04, -1.5457e-04, 1.1021e-05),
    14: (1.796, -1.9183e-02, -5.0302e-03, -6.0696e-03, 7.1192e-03, -4.4447e-03, 1.686e-03, -3.8561e-04, 4.8022e-05, -2.4628e-06),
    15: (-3.1972, -3.1754e-03, -5.5842e-03, -2.1017e-03, 1.7858e-03, -5.9677e-04, 1.1506e-04, -1.287e-05, 7.4669e-07, -1.6087e-08),
    16: (36.62, -3.3856e-02, -4.1224e-03, 1.2725e-03, -9.5766e-04, 3.6266e-04, -1.6279e-05, -1.1794e-05, 1.9632e-06, -9.081e-08),
    17: (19.683, 1.1614e-02, -1.9067e-02, 8.0948e-03, -2.5998e-03, 5.9744e-04, -8.7095e-05, 7.5565e-06, -3.5641e-07, 7.0512e-09),
    18: (16.191, -6.4656e-02, 2.959e-02, -8.0602e-03, 1.3336e-03, -1.3645e-04, 8.7501e-06, -3.4415e-07, 7.6171e-09, -7.2864e-11),
    19: (-9.9618, -3.3964e-02, 1.2107e-02, -2.8002e-03, 4.3832e-04, -4.7938e-05, 3.4655e-06, -1.5337e-07, 3.73e-09, -3.8133e-11),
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
