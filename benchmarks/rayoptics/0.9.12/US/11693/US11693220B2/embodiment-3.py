"""US11693220B2/embodiment-3: miniature camera lens, 8 elements, 8.269 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.269 / 2.4
HALF_FIELD = 20.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.48, None),  # 1: stop
    (3.223, 0.722, (1.5444, 55.82)),
    (15.027, 0.048, None),
    (13.209, 0.33, (1.661, 20.53)),
    (5.868, 0.045, None),  # 5
    (3.61, 0.92, (1.5444, 55.82)),
    (9.31, 0.539, None),
    (-4.956, 0.451, (1.64, 23.54)),
    (-5.685, 0.293, None),
    (4.609, 0.336, (1.5661, 37.71)),  # 10
    (2.766, 0.712, None),
    (77.51, 0.646, (1.5444, 55.82)),
    (-13.957, 0.552, None),
    (-7.475, 0.629, (1.661, 20.53)),
    (-5.939, 0.633, None),  # 15
    (-18.0, 0.513, (1.5346, 55.69)),
    (5.612, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.79, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.073118, -5.9056e-04, 3.6239e-05, -8.19e-06, 6.6292e-06, 2.1398e-06, -9.8196e-09, -2.0686e-07),
    3: (54.831, -1.7864e-03, 6.1313e-05, 1.36e-05, -1.7315e-06, -4.3173e-07, -6.8314e-07, -5.3024e-07),
    4: (-7.1884, -1.7362e-05, 9.6929e-05, 2.9457e-05, 4.1313e-06, -2.4067e-07, 1.675e-08, -1.8128e-07),
    5: (0.69382, -3.4924e-05, -2.1305e-04, -4.5354e-05, 2.8771e-06, 2.7858e-06, -8.879e-07, -2.5337e-07),
    6: (0.52126, 1.8675e-03, 2.1944e-04, 6.4896e-05, -1.8709e-06, -1.5808e-06, -2.1094e-07, -1.2511e-06),
    7: (-12.849, -2.4378e-03, -3.2659e-04, 4.5362e-06, 1.5603e-05, -9.4327e-06, -1.2244e-05, -2.8533e-06),
    8: (5.1685, -2.0235e-03, 1.4506e-04, 2.9418e-04, -7.5974e-05, -3.4294e-05, 1.5785e-06, 1.066e-07),
    9: (7.0044, 3.4714e-03, -1.9834e-04, -2.032e-04, 5.0901e-05, 3.2992e-07, -5.2569e-06, 2.1208e-06),
    10: (-19.092, -1.1129e-02, -2.1648e-03, -4.9657e-05, -6.2543e-05, 1.4593e-05, 2.2326e-05, -1.0786e-05),
    11: (-6.5853, -5.7306e-04, -5.3149e-04, 1.4501e-04, 9.7841e-05, 4.5593e-05, -2.7107e-06, -3.6097e-07),
    12: (62.51, -1.7736e-02, -2.9543e-03, -5.7914e-04, -9.5274e-05, -5.0725e-05, 1.2701e-06, 7.928e-06),
    13: (22.616, -1.3606e-02, -1.3721e-03, -6.297e-04, -5.8263e-05, 1.836e-05, 2.6855e-06, 8.2773e-07),
    14: (10.864, -8.7042e-03, -1.8819e-03, -6.0904e-04, 5.3805e-05, -4.0796e-07, -1.0763e-06, 1.8238e-06),
    15: (3.0238, 1.4021e-03, -3.9676e-03, 2.7346e-04, 1.833e-05, -2.3981e-07, -3.4804e-08, 1.2118e-07),
    16: (22.498, -2.6737e-02, 2.1433e-03, 4.731e-05, 1.4405e-06, 3.7249e-08, -8.2421e-09, -3.2241e-09),
    17: (-24.103, -2.4092e-02, 1.5462e-03, -3.6333e-05, -4.8971e-06, -4.5834e-08, 7.3704e-09, 3.0957e-09),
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
