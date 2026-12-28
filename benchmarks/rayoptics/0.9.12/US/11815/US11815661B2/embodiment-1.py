"""US11815661B2/embodiment-1: miniature camera lens, 9 elements, 6.74 mm, f/1.86. RayOptics 0.9.12.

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
EPD = 6.74 / 1.86
HALF_FIELD = 41.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.795, None),  # 1: stop
    (2.477, 0.967, (1.545, 56.1)),
    (15.336, 0.048, None),
    (11.387, 0.25, (1.667, 19.9)),
    (4.929, 0.465, None),  # 5
    (15.352, 0.251, (1.686, 18.4)),
    (13.476, 0.136, None),
    (58.824, 0.431, (1.544, 56)),
    (39.646, 0.19, None),
    (28.621, 0.416, (1.544, 56)),  # 10
    (-10.03, 0.059, None),
    (-11.871, 0.364, (1.561, 39.5)),
    (39.635, 0.568, None),
    (8.083, 0.418, (1.576, 36.1)),
    (5.412, 0.161, None),  # 15
    (2.906, 0.572, (1.545, 54.9)),
    (9.317, 0.914, None),
    (-6.767, 0.589, (1.544, 56)),
    (4.848, 0.0, None),
    (0.0, 0.5, None),  # 20
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.4281, 3.2179e-03, 4.6981e-03, -4.872e-03, 3.6955e-03, -1.5719e-03, 3.6368e-04, -3.6166e-05, 0.0, 0.0),
    3: (-40.775, -1.6245e-02, 2.5987e-02, -1.7479e-02, 7.3494e-03, -1.9714e-03, 3.07e-04, -2.1977e-05, 0.0, 0.0),
    4: (3.7009, -2.6645e-02, 3.6413e-02, -2.3247e-02, 9.5179e-03, -2.1729e-03, 2.2437e-04, 0.0, 0.0, 0.0),
    5: (5.8698, -1.8657e-02, 1.7851e-02, -1.3593e-02, 7.7586e-03, -2.4002e-03, 3.3867e-04, 0.0, 0.0, 0.0),
    6: (-1.7279, -3.0658e-02, 4.2636e-03, -6.7542e-03, 7.3252e-03, -2.4518e-03, 2.4525e-04, 0.0, 0.0, 0.0),
    7: (30.0, -2.3319e-02, 2.5602e-03, -1.2482e-02, 1.3127e-02, -4.4232e-03, 5.2516e-04, 0.0, 0.0, 0.0),
    8: (-1.0, 8.3522e-03, -3.1153e-02, 4.4914e-02, -5.5218e-02, 4.0957e-02, -1.7171e-02, 3.8295e-03, -3.5192e-04, 0.0),
    9: (-99.0, 7.6391e-03, -4.7007e-02, 5.5061e-02, -4.2329e-02, 1.9835e-02, -5.6009e-03, 9.0903e-04, -6.5047e-05, 0.0),
    10: (-8.3276, 1.3449e-02, -4.8157e-02, 1.5709e-02, 1.3214e-02, -1.7087e-02, 8.4771e-03, -2.1872e-03, 2.896e-04, -1.5652e-05),
    11: (5.4072, 7.7271e-02, -9.5246e-02, 4.542e-02, -1.0873e-02, 1.2986e-03, -4.8934e-05, -4.0118e-06, 3.2161e-07, 0.0),
    12: (5.8924, 2.896e-02, -5.0801e-02, 3.0597e-02, -1.0024e-02, 2.1079e-03, -3.0165e-04, 2.7025e-05, -1.1045e-06, 0.0),
    13: (39.714, -4.0424e-02, 2.0325e-03, 9.647e-03, -6.8345e-03, 2.2811e-03, -4.1445e-04, 4.1774e-05, -2.1863e-06, 4.5977e-08),
    14: (-5.7235, 2.7999e-03, -1.7867e-02, 8.7105e-03, -2.5956e-03, 3.8444e-04, -2.3609e-05, 1.4876e-07, 2.5299e-08, 0.0),
    15: (-34.068, -5.2976e-03, -1.5238e-02, 8.7439e-03, -2.6974e-03, 4.7432e-04, -4.7053e-05, 2.4905e-06, -5.8697e-08, 2.7784e-10),
    16: (-1.1831, -4.1742e-02, 4.5861e-03, -4.0406e-03, 1.9527e-03, -4.4873e-04, 5.5757e-05, -3.855e-06, 1.3984e-07, -2.0785e-09),
    17: (-7.8359, 1.0661e-02, -1.2059e-02, 2.4524e-03, -9.1127e-05, -4.2659e-05, 7.7307e-06, -5.8464e-07, 2.1559e-08, -3.1847e-10),
    18: (-0.00000000054619, -4.6123e-02, 1.3509e-02, -2.4639e-03, 3.118e-04, -2.5934e-05, 1.3748e-06, -4.4609e-08, 8.0604e-10, -6.1985e-12),
    19: (-1.0191, -5.0961e-02, 1.1969e-02, -1.8832e-03, 1.7886e-04, -9.5484e-06, 2.2156e-07, 2.1738e-09, -2.1165e-10, 2.9799e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
