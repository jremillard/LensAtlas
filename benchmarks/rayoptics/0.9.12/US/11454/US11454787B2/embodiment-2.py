"""US11454787B2/embodiment-2: wide-angle lens, 8 elements, 7.638 mm, f/1.95. RayOptics 0.9.12.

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
EPD = 7.638 / 1.95
HALF_FIELD = 45.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.45, None),  # 1: stop
    (3.427, 0.32, (1.545, 55.81)),
    (3.864, 0.421, None),
    (6.865, 0.23, (1.6701, 19.39)),
    (6.7, 0.026, None),  # 5
    (7.149, 0.988, (1.545, 55.81)),
    (-10.992, 0.161, None),
    (15.228, 0.26, (1.6701, 19.39)),
    (8.363, 0.986, None),
    (38.719, 0.27, (1.661, 20.53)),  # 10
    (26.085, 0.428, None),
    (6.628, 0.506, (1.6153, 25.94)),
    (4.603, 0.635, None),
    (3.468, 1.132, (1.545, 55.81)),
    (14.638, 1.758, None),  # 15
    (-4.42, 0.684, (1.545, 55.81)),
    (14.168, 0.383, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.241, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.2893, 1.176e-03, -2.663e-03, 2.3183e-03, -2.0553e-03, 1.1458e-03, -4.2455e-04, 9.8298e-05, -1.2614e-05, 6.7158e-07),
    3: (-0.47037, -1.0481e-03, -4.3366e-03, 4.0805e-03, -3.4333e-03, 1.912e-03, -7.0844e-04, 1.6476e-04, -2.0699e-05, 1.0024e-06),
    4: (9.7812, -1.016e-02, -1.3176e-02, 1.0685e-02, -4.863e-03, 1.0332e-03, 6.8408e-05, -9.1304e-05, 1.9982e-05, -1.599e-06),
    5: (-15.752, 3.1299e-02, -6.7495e-02, 6.4329e-02, -3.6158e-02, 1.2595e-02, -2.6914e-03, 3.3203e-04, -2.0059e-05, 3.3084e-07),
    6: (10.318, 3.2309e-02, -6.6735e-02, 6.3613e-02, -3.5756e-02, 1.2183e-02, -2.4603e-03, 2.5904e-04, -7.8857e-06, -5.0598e-07),
    7: (1.2656, -7.4916e-03, -7.8196e-04, 1.9409e-03, -1.2263e-03, 4.8621e-04, -1.3275e-04, 2.4529e-05, -2.7905e-06, 1.4341e-07),
    8: (36.988, -1.3495e-03, -2.5712e-03, 3.4496e-03, -1.7059e-03, 4.5579e-04, -5.9046e-05, 4.0025e-07, 7.2294e-07, -5.6101e-08),
    9: (7.9801, 2.201e-03, -2.5937e-03, 2.1868e-03, -8.4927e-04, 1.3408e-04, 1.3456e-05, -8.9156e-06, 1.3201e-06, -6.9113e-08),
    10: (99.0, 1.0047e-02, -1.6741e-02, 5.5963e-03, -1.6668e-05, -7.3922e-04, 2.9779e-04, -5.7854e-05, 5.7909e-06, -2.3815e-07),
    11: (93.776, 1.7379e-02, -2.1538e-02, 7.8004e-03, -1.3168e-03, -8.3677e-05, 8.6506e-05, -1.749e-05, 1.6181e-06, -5.8305e-08),
    12: (-68.221, 9.9597e-03, -4.0697e-03, 7.6831e-04, -1.1424e-04, 1.6987e-05, -3.4369e-06, 5.0369e-07, -3.8569e-08, 1.1649e-09),
    13: (-32.442, -1.1709e-02, 5.1434e-03, -1.93e-03, 4.8633e-04, -8.2674e-05, 9.0339e-06, -6.0433e-07, 2.2453e-08, -3.5349e-10),
    14: (-8.7454, -1.5889e-03, 5.2127e-05, -1.4305e-04, 2.3752e-05, -2.6696e-06, 1.9995e-07, -7.9166e-09, 9.2769e-11, 1.5939e-12),
    15: (6.2763, -6.5269e-04, -1.4215e-04, -4.401e-05, 4.7137e-06, -7.3896e-08, -9.1981e-09, 4.9564e-10, -9.0064e-12, 4.984e-14),
    16: (-0.61952, -1.108e-02, 1.4134e-03, -9.7745e-05, 9.3618e-06, -7.5809e-07, 3.6743e-08, -1.0125e-09, 1.4834e-11, -9.0239e-14),
    17: (3.526, -7.2185e-03, 2.6888e-04, 1.2226e-05, -2.146e-06, 1.2845e-07, -4.4678e-09, 9.2659e-11, -1.043e-12, 4.8297e-15),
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
