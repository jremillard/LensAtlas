"""US11221466B2/embodiment-1: miniature camera lens, 7 elements, 5.54 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.54 / 1.6
HALF_FIELD = 39.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.695, None),  # 1: stop
    (2.391, 0.967, (1.545, 55.81)),
    (8.521, 0.091, None),
    (4.678, 0.255, (1.661, 20.53)),
    (3.315, 0.747, None),  # 5
    (13.812, 0.236, (1.661, 20.53)),
    (7.163, 0.056, None),
    (11.792, 0.613, (1.545, 55.81)),
    (-26.707, 0.449, None),
    (4.015, 0.32, (1.6359, 23.82)),  # 10
    (2.97, 0.263, None),
    (2.615, 0.516, (1.545, 55.81)),
    (-19.942, 0.651, None),
    (-4.591, 0.466, (1.5346, 55.69)),
    (3.479, 0.281, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.558, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.06219, -1.833e-04, 3.4177e-03, -6.1285e-03, 7.2891e-03, -5.5252e-03, 2.6066e-03, -7.4889e-04, 1.1897e-04, -8.276e-06),
    3: (-16.439, -4.9708e-02, 5.0118e-02, -3.3692e-02, 1.4738e-02, -3.6822e-03, 1.1844e-04, 2.1223e-04, -5.7545e-05, 4.9179e-06),
    4: (4.1808, -8.5737e-02, 6.2553e-02, -2.1309e-02, -1.0866e-02, 1.9309e-02, -1.2071e-02, 4.1504e-03, -7.6934e-04, 6.0472e-05),
    5: (3.5757, -4.7288e-02, 2.0459e-02, 1.984e-02, -5.7826e-02, 6.7876e-02, -4.8107e-02, 2.1079e-02, -5.2606e-03, 5.7537e-04),
    6: (66.952, -3.2461e-02, -3.5052e-03, -1.0305e-04, 1.4161e-02, -3.6275e-02, 3.5652e-02, -1.784e-02, 4.5178e-03, -4.5075e-04),
    7: (-32.198, -2.1647e-02, -2.8725e-02, 5.3913e-02, -4.6167e-02, 1.8563e-02, -4.1608e-03, 1.0298e-03, -2.9897e-04, 3.8729e-05),
    8: (20.153, -3.0275e-02, -1.3858e-02, 2.8748e-03, 4.1728e-02, -6.0606e-02, 3.8204e-02, -1.2484e-02, 2.0811e-03, -1.4078e-04),
    9: (60.376, -4.0433e-02, 2.6811e-02, -5.6267e-02, 6.3608e-02, -4.5274e-02, 2.0825e-02, -5.9445e-03, 9.5274e-04, -6.4873e-05),
    10: (-26.407, -4.8109e-02, 7.0223e-02, -5.8531e-02, 2.8054e-02, -8.6888e-03, 1.6025e-03, -1.3362e-04, -2.8405e-06, 9.0957e-07),
    11: (-19.596, -8.9626e-02, 7.5038e-02, -3.9268e-02, 1.0989e-02, -1.4111e-03, -1.1062e-04, 7.3997e-05, -1.096e-05, 5.702e-07),
    12: (-9.1461, -1.1892e-02, -2.1018e-02, 1.48e-02, -6.3386e-03, 1.4323e-03, -1.5457e-04, 4.3484e-07, 1.5972e-06, -1.0905e-07),
    13: (40.061, 4.4565e-02, -4.9467e-02, 2.3928e-02, -7.1938e-03, 1.3882e-03, -1.7393e-04, 1.3925e-05, -6.5441e-07, 1.3772e-08),
    14: (-0.59168, -8.7411e-02, 2.3647e-02, -1.761e-03, -1.1223e-04, 2.7484e-05, -1.6301e-06, 1.3984e-08, 2.0417e-09, -5.8484e-11),
    15: (-15.882, -5.7998e-02, 2.0122e-02, -4.6306e-03, 7.3459e-04, -8.6272e-05, 7.3108e-06, -4.0626e-07, 1.2918e-08, -1.7642e-10),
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
