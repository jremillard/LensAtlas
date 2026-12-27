"""US11892602B2/embodiment-3: miniature camera lens, 8 elements, 6.471 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 6.471 / 2.8
HALF_FIELD = 27.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.45, None),  # 1: stop
    (1.631, 0.827, (1.5346, 55.69)),
    (11.039, 0.03, None),
    (5.893, 0.245, (1.6359, 23.82)),
    (4.123, 0.141, None),  # 5
    (20.105, 0.242, (1.6501, 21.44)),
    (8.617, 0.163, None),
    (-9.222, 0.347, (1.6153, 25.94)),
    (-4.703, 0.1, None),
    (-6.975, 0.511, (1.67, 19.39)),  # 10
    (9.732, 0.41, None),
    (6.508, 0.271, (1.5346, 55.69)),
    (3.237, 0.348, None),
    (-10.482, 1.0, (1.6153, 25.94)),
    (-5.119, 0.03, None),  # 15
    (7.218, 0.812, (1.5346, 55.69)),
    (3.936, 0.2, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.788, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.081369, 3.6357e-03, -4.6207e-04, 5.0792e-03, -1.7828e-02, 3.5206e-02, -4.7103e-02, 3.7032e-02, -1.6031e-02, 2.8322e-03),
    3: (52.185, -3.6991e-02, 2.0644e-01, -5.6676e-01, 8.9007e-01, -8.8838e-01, 5.7263e-01, -2.3447e-01, 5.5228e-02, -5.2411e-03),
    4: (23.83, -6.502e-02, 2.3782e-01, -5.8584e-01, 8.6711e-01, -7.5225e-01, 3.7891e-01, -1.032e-01, 1.1951e-02, -5.7584e-05),
    5: (-76.169, 1.0157e-01, -1.7742e-01, 4.321e-01, -9.6035e-01, 1.6672e+00, -1.8769e+00, 1.2674e+00, -4.6603e-01, 7.2027e-02),
    6: (68.75, -2.9511e-02, 5.0927e-02, -1.5312e-01, 3.4023e-01, -4.7502e-01, 3.8203e-01, -1.2e-01, 0.0, 0.0),
    7: (-81.721, -2.1881e-02, 3.4158e-02, -8.6646e-02, 2.4983e-01, -4.6589e-01, 4.2216e-01, -1.0426e-01, 0.0, 0.0),
    8: (16.903, -3.5536e-02, 3.9057e-02, -1.3827e-01, 3.5566e-01, -7.177e-01, 6.5565e-01, -2.0381e-01, 0.0, 0.0),
    9: (7.7882, -1.2808e-02, 6.8442e-04, -1.4484e-01, 3.1956e-01, -4.5339e-01, 2.7069e-01, -3.6703e-02, 0.0, 0.0),
    10: (45.816, -6.7008e-02, -2.5699e-02, -1.0089e-01, 1.6244e-01, -2.9239e-02, -2.1424e-01, 1.7553e-01, 0.0, 0.0),
    11: (-7.9329, -4.5107e-02, 4.9043e-02, -9.8213e-02, 1.561e-01, -1.2726e-01, 5.1997e-02, -8.3617e-03, 0.0, 0.0),
    12: (18.515, -2.5201e-01, 1.4544e-01, -1.8263e-02, -9.3299e-02, 1.386e-01, -8.2658e-02, 1.5611e-02, 3.3042e-03, -1.2438e-03),
    13: (-21.176, -1.4833e-01, 2.8244e-02, 7.5421e-02, -1.2539e-01, 1.1375e-01, -5.926e-02, 1.6931e-02, -2.3824e-03, 1.1722e-04),
    14: (27.463, 5.0865e-02, -8.3803e-02, 6.3546e-02, -3.1401e-02, 1.2209e-02, -3.7715e-03, 8.0721e-04, -9.9723e-05, 5.3032e-06),
    15: (-29.703, -3.1778e-02, 3.985e-03, -1.3417e-03, -2.1008e-03, 2.43e-03, -1.0895e-03, 2.6127e-04, -3.3327e-05, 1.7822e-06),
    16: (-3.887, -1.0911e-01, 3.0421e-02, -5.6589e-03, -3.0934e-03, 2.6704e-03, -8.2894e-04, 1.4015e-04, -1.3548e-05, 6.0158e-07),
    17: (-2.3122, -7.8954e-02, 2.8221e-02, -9.1726e-03, 2.2175e-03, -3.8834e-04, 4.9588e-05, -4.5069e-06, 2.6115e-07, -7.2043e-09),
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
