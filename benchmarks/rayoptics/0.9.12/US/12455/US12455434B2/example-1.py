"""US12455434B2/example-1: miniature camera lens, 8 elements, 7.762 mm, f/2.27. RayOptics 0.9.12.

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
EPD = 7.762 / 2.27
HALF_FIELD = 36.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.25, None),  # 1: stop
    (2.677, 0.722, (1.544, 56.44)),
    (7.699, 0.074, None),
    (3.905, 0.32, (1.671, 19.24)),
    (2.792, 0.123, None),  # 5
    (5.902, 0.685, (1.544, 56.44)),
    (40.728, 0.63, None),
    (-18.554, 0.3, (1.544, 56.44)),
    (-59.57, 0.402, None),
    (-10.984, 0.576, (1.68, 18.42)),  # 10
    (-10.294, 0.476, None),
    (-6.257, 0.447, (1.535, 55.69)),
    (-14.587, 0.03, None),
    (7.519, 0.656, (1.535, 55.69)),
    (6.595, 0.144, None),  # 15
    (2.576, 0.706, (1.535, 55.69)),
    (2.124, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.445, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.8017076, 2.593746e-03, 4.806768e-03, -9.832858e-05, -6.512751e-03, 8.255804e-03, -4.949117e-03, 1.612586e-03, -2.737319e-04, 1.863832e-05),
    3: (0.0, -2.240388e-02, 4.618116e-02, -3.557137e-02, 8.87923e-03, 8.24867e-03, -8.514213e-03, 3.501365e-03, -7.278077e-04, 6.190769e-05),
    4: (-1.154937, -4.528877e-02, 5.210962e-02, -4.239714e-02, 1.405609e-02, 6.573541e-03, -8.382236e-03, 3.498609e-03, -7.034317e-04, 5.660198e-05),
    5: (-3.514627, -5.006525e-03, 1.597837e-02, -3.359029e-02, 5.842074e-02, -6.361819e-02, 4.274666e-02, -1.699084e-02, 3.63283e-03, -3.219116e-04),
    6: (0.0, 2.173294e-02, -1.645623e-02, 3.064603e-02, -2.187957e-02, 3.287537e-03, 6.562115e-03, -4.804148e-03, 1.311708e-03, -1.291383e-04),
    7: (0.0, -4.157946e-03, 2.886564e-02, -5.741224e-02, 7.218199e-02, -5.142019e-02, 1.90919e-02, -2.151906e-03, -6.556322e-04, 1.631755e-04),
    8: (0.0, -4.424057e-02, 2.109847e-03, -1.200883e-02, 1.454796e-02, -9.419142e-03, 1.158208e-03, 2.098531e-03, -1.170867e-03, 1.899709e-04),
    9: (0.0, -5.313009e-02, 1.160181e-02, -8.385552e-03, -6.810444e-03, 1.900212e-02, -1.666973e-02, 7.502666e-03, -1.742694e-03, 1.658218e-04),
    10: (-275.4436, -7.107755e-02, 4.204458e-02, -1.862914e-02, -9.921771e-04, 7.013345e-03, -4.004416e-03, 1.00652e-03, -1.031579e-04, 1.062161e-06),
    11: (-306.1506, -6.911096e-02, 4.950431e-02, -2.659236e-02, 4.939301e-03, 3.37525e-03, -2.486479e-03, 6.956137e-04, -9.303634e-05, 4.909433e-06),
    12: (-9.073833, 2.482841e-02, 9.922034e-04, -1.348744e-02, 7.950444e-03, -2.65979e-03, 5.715194e-04, -8.09343e-05, 6.730844e-06, -2.700977e-07),
    13: (-27.76039, 1.560053e-03, 1.61611e-02, -1.001018e-02, 2.417309e-03, -2.287221e-04, -1.645972e-05, 6.107306e-06, -5.525963e-07, 1.759887e-08),
    14: (-0.03397817, -2.39861e-02, 1.007993e-02, -6.6003e-03, 2.218897e-03, -4.584885e-04, 5.899371e-05, -4.48738e-06, 1.835556e-07, -3.150692e-09),
    15: (0.06695992, -2.647156e-03, -2.062844e-03, -1.539249e-03, 7.343806e-04, -1.543669e-04, 1.813754e-05, -1.20894e-06, 4.26716e-08, -6.202587e-10),
    16: (-1.215761, -1.025805e-01, 3.078871e-02, -7.603569e-03, 1.256651e-03, -1.310145e-04, 8.551093e-06, -3.398209e-07, 7.546501e-09, -7.224922e-11),
    17: (-5.685665, -5.104882e-02, 1.287009e-02, -2.667577e-03, 3.706962e-04, -3.272543e-05, 1.818574e-06, -6.209533e-08, 1.196357e-09, -9.900442e-12),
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
