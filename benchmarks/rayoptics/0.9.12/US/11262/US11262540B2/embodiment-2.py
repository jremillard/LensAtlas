"""US11262540B2/embodiment-2: miniature camera lens, 8 elements, 5.13 mm, f/1.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.13 / 1.56
HALF_FIELD = 23.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.01, 0.98, (1.545, 56.1)),  # 1
    (-11.396, 0.077, None),
    (-11.113, 0.255, (1.65, 28)),
    (-15.844, -0.066, None),
    (0.0, 0.092, None),  # 5: stop
    (4.642, 0.18, (1.669, 19.5)),
    (2.517, 0.242, None),
    (4.751, 0.278, (1.639, 23.5)),
    (2.616, 0.522, None),
    (5.448, 0.283, (1.65, 21.5)),  # 10
    (14.961, 0.2, None),
    (-18.166, 0.574, (1.672, 18.8)),
    (-14.894, 0.629, None),
    (1.704, 0.292, (1.544, 55.9)),
    (1.615, 0.666, None),  # 15
    (-2.878, 0.279, (1.688, 18.7)),
    (-17.953, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.091, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.38546, -2.4107e-03, 1.8521e-02, -2.0649e-02, 1.204e-02, -3.4675e-03, 3.2888e-04, 0.0, 0.0),
    2: (-50.0, 1.1382e-02, 5.8912e-03, -6.4475e-03, 7.8321e-04, 2.0852e-04, 0.0, 0.0, 0.0),
    3: (-38.697, -2.4848e-02, 4.9651e-02, -3.4581e-02, 9.946e-03, -8.865e-04, 0.0, 0.0, 0.0),
    4: (63.869, 2.7928e-02, -1.6609e-02, -3.9789e-03, 6.4554e-03, -2.0111e-03, 1.8438e-04, 0.0, 0.0),
    6: (-5.5442, -6.9479e-02, 2.3298e-01, -3.317e-01, 2.2356e-01, -6.9416e-02, 8.1147e-03, 0.0, 0.0),
    7: (-8.6951, -1.3821e-01, 3.5136e-01, -2.0806e-01, -6.7145e-02, 1.218e-01, -3.3562e-02, 0.0, 0.0),
    8: (-5.7395, -2.1465e-01, 4.8879e-01, -3.4607e-01, 3.7788e-02, 6.148e-02, -2.064e-02, 0.0, 0.0),
    9: (1.8708, -1.7568e-01, 2.9066e-01, -6.2755e-02, -3.534e-01, 4.2034e-01, -2.0387e-01, 3.6974e-02, 0.0),
    10: (-13.183, -2.0134e-01, 3.1565e-01, -6.8233e-01, 9.0729e-01, -7.4012e-01, 3.1004e-01, -4.9699e-02, 0.0),
    11: (-90.0, -1.7781e-01, 2.4726e-01, -3.3296e-01, 3.6526e-01, -2.8247e-01, 1.2454e-01, -2.1852e-02, 0.0),
    12: (12.407, -9.0865e-02, 1.5525e-01, -8.7085e-02, 2.7898e-02, -5.1207e-03, 3.9186e-04, 0.0, 0.0),
    13: (35.55, -9.237e-02, 1.0693e-01, -6.608e-02, 2.8529e-02, -5.9526e-03, 1.6928e-04, 6.4342e-05, 0.0),
    14: (-4.9523, -1.526e-01, 6.0657e-03, 3.6583e-02, -2.2972e-02, 6.9555e-03, -1.0604e-03, 6.4788e-05, 0.0),
    15: (-1.7479, -2.1352e-01, 4.7865e-02, 3.3178e-02, -3.3136e-02, 1.2058e-02, -2.112e-03, 1.4854e-04, 0.0),
    16: (-10.364, -2.8107e-01, 3.8726e-01, -2.3914e-01, 8.2801e-02, -1.6657e-02, 1.8498e-03, -9.3831e-05, 9.5301e-07),
    17: (59.343, -3.7829e-01, 4.8242e-01, -2.9209e-01, 1.0396e-01, -2.2821e-02, 3.0493e-03, -2.2789e-04, 7.3197e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
