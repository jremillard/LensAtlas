"""US11221466B2/embodiment-3: miniature camera lens, 7 elements, 5.591 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.591 / 1.6
HALF_FIELD = 39.34

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.69, None),  # 1: stop
    (2.355, 1.0, (1.545, 55.81)),
    (5.653, 0.04, None),
    (3.857, 0.271, (1.661, 20.53)),
    (3.342, 0.772, None),  # 5
    (31.396, 0.23, (1.661, 20.53)),
    (13.46, 0.065, None),
    (17.23, 0.556, (1.545, 55.81)),
    (-97.635, 0.497, None),
    (3.199, 0.321, (1.6359, 23.82)),  # 10
    (3.024, 0.341, None),
    (3.212, 0.559, (1.545, 55.81)),
    (-22.759, 0.581, None),
    (-4.65, 0.475, (1.5346, 55.69)),
    (3.384, 0.281, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.494, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.055151, 7.3633e-04, -7.0579e-05, 2.2909e-03, -4.4161e-03, 4.3584e-03, -2.5363e-03, 8.6549e-04, -1.6214e-04, 1.2609e-05),
    3: (-29.507, -1.2319e-01, 1.9659e-01, -2.0636e-01, 1.5541e-01, -8.3936e-02, 3.1358e-02, -7.6449e-03, 1.0889e-03, -6.8503e-05),
    4: (2.8711, -1.5488e-01, 1.8303e-01, -1.5779e-01, 9.7293e-02, -4.2913e-02, 1.3352e-02, -2.7776e-03, 3.4753e-04, -1.9048e-05),
    5: (3.6466, -3.898e-02, 7.9666e-03, 5.7588e-02, -1.3333e-01, 1.5965e-01, -1.1824e-01, 5.407e-02, -1.3972e-02, 1.5622e-03),
    6: (120.0, -6.3842e-03, -4.1839e-02, 2.0602e-02, 2.6179e-02, -6.5907e-02, 5.9915e-02, -2.8976e-02, 7.3865e-03, -7.7001e-04),
    7: (-12.299, -2.9581e-03, -2.8539e-02, -1.5541e-02, 6.0365e-02, -6.4279e-02, 3.4507e-02, -1e-02, 1.5152e-03, -9.6044e-05),
    8: (60.305, -4.0473e-02, 5.8845e-02, -1.4463e-01, 1.9682e-01, -1.5872e-01, 7.7023e-02, -2.1902e-02, 3.3637e-03, -2.1584e-04),
    9: (-99.0, -7.6146e-02, 7.9648e-02, -1.0696e-01, 9.5192e-02, -5.6203e-02, 2.1942e-02, -5.4386e-03, 7.7347e-04, -4.7568e-05),
    10: (-21.192, -4.6255e-02, 5.9662e-02, -4.4304e-02, 1.9106e-02, -5.3589e-03, 8.9981e-04, -6.7845e-05, -1.8841e-06, 4.7003e-07),
    11: (-17.612, -8.5747e-02, 7.3597e-02, -3.8411e-02, 1.158e-02, -2.0908e-03, 1.791e-04, 6.4599e-06, -2.7448e-06, 1.6955e-07),
    12: (-10.638, -1.3258e-02, -1.7009e-02, 1.0497e-02, -3.2823e-03, 2.1018e-04, 1.313e-04, -3.8453e-05, 4.4053e-06, -1.9073e-07),
    13: (37.556, 3.5838e-02, -4.3144e-02, 1.9521e-02, -5.3313e-03, 8.9475e-04, -9.0818e-05, 5.3702e-06, -1.6737e-07, 2.062e-09),
    14: (-0.64756, -8.0914e-02, 2.1283e-02, -1.6548e-03, -4.8776e-05, 1.2135e-05, 1.5626e-07, -1.0792e-07, 6.6954e-09, -1.3521e-10),
    15: (-18.678, -5.0838e-02, 1.5887e-02, -2.9708e-03, 3.3372e-04, -2.4174e-05, 1.1849e-06, -4.1072e-08, 1.0538e-09, -1.6094e-11),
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
