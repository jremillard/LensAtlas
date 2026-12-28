"""US11822059B2/embodiment-1: miniature camera lens, 9 elements, 5.51 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.51 / 1.9
HALF_FIELD = 37.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.385, None),  # 1: stop
    (2.686, 0.338, (1.5444, 55.82)),
    (3.349, 0.225, None),
    (3.09, 0.674, (1.5444, 55.82)),
    (-13.993, 0.1, None),  # 5
    (8.13, 0.2, (1.67, 19.39)),
    (2.912, 0.578, None),
    (65.561, 0.246, (1.67, 19.39)),
    (447.993, 0.1, None),
    (-18.264, 0.305, (1.5346, 55.69)),  # 10
    (-19.539, 0.1, None),
    (-18.501, 0.4, (1.5346, 55.69)),
    (-12.638, 0.206, None),
    (4.119, 0.341, (1.5872, 28.3)),
    (3.202, 0.258, None),  # 15
    (2.677, 0.623, (1.5444, 55.82)),
    (24.664, 0.832, None),
    (-10.81, 0.403, (1.5346, 55.69)),
    (2.881, 0.221, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.563, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.11388, -8.2269e-03, 3.1895e-02, -9.036e-02, 1.5115e-01, -1.5839e-01, 1.0415e-01, -4.1706e-02, 9.2715e-03, -8.7694e-04),
    3: (0.11895, 3.2171e-03, -3.043e-03, 1.0735e-02, -1.5188e-02, 1.1216e-02, -4.0934e-03, 5.5538e-04, 0.0, 0.0),
    4: (1.6793, -3.9328e-03, 6.0052e-03, -1.4498e-02, 1.3911e-02, -7.5877e-03, 2.3003e-03, -3.0315e-04, 0.0, 0.0),
    5: (-99.0, 9.5938e-03, -2.0841e-02, 2.0442e-02, -1.574e-02, 7.9424e-03, -2.0412e-03, 1.9608e-04, 0.0, 0.0),
    6: (-0.85315, -2.457e-02, 1.6634e-02, -5.6758e-03, 2.7666e-03, -1.0689e-03, 2.3239e-04, -2.6976e-05, 0.0, 0.0),
    7: (-0.7271, -3.2995e-02, 2.5052e-02, -3.6251e-03, -3.057e-03, 2.8826e-03, -9.7638e-04, 1.2099e-04, 0.0, 0.0),
    8: (99.0, 1.8708e-03, -1.4349e-01, 3.1323e-01, -4.815e-01, 4.7918e-01, -3.0598e-01, 1.2134e-01, -2.7254e-02, 2.6553e-03),
    9: (-99.0, 5.9327e-02, -2.5593e-01, 4.1252e-01, -4.6142e-01, 3.4686e-01, -1.7175e-01, 5.3693e-02, -9.5805e-03, 7.4414e-04),
    10: (98.196, 1.0661e-01, -2.9973e-01, 4.1946e-01, -3.6771e-01, 2.1491e-01, -8.5263e-02, 2.2177e-02, -3.3778e-03, 2.2576e-04),
    11: (53.165, 7.7539e-02, -2.2315e-01, 2.4849e-01, -1.4442e-01, 4.6338e-02, -7.9233e-03, 5.7503e-04, 0.0, 0.0),
    12: (63.722, 6.5148e-02, -1.7177e-01, 1.7165e-01, -8.9375e-02, 2.5594e-02, -3.7686e-03, 2.2041e-04, 0.0, 0.0),
    13: (36.048, 1.1315e-02, -8.9538e-02, 9.9694e-02, -7.1187e-02, 3.6807e-02, -1.3464e-02, 3.2333e-03, -4.4281e-04, 2.5642e-05),
    14: (-17.632, -3.3839e-02, 1.4781e-02, -5.9833e-03, -1.2349e-03, 2.8581e-03, -1.5435e-03, 4.0153e-04, -5.1311e-05, 2.5876e-06),
    15: (-3.837, -1.3468e-01, 1.0833e-01, -6.7637e-02, 2.8458e-02, -7.5292e-03, 1.0704e-03, -4.2791e-05, -6.6536e-06, 6.1622e-07),
    16: (-5.615, -4.0206e-02, 1.4727e-02, -7.2109e-03, 6.6264e-04, 7.1231e-04, -3.6309e-04, 7.7141e-05, -7.7011e-06, 2.9433e-07),
    17: (50.38, 3.6789e-02, -2.8316e-02, 9.8467e-03, -2.6143e-03, 5.0498e-04, -6.2831e-05, 4.6208e-06, -1.7857e-07, 2.6909e-09),
    18: (-2.0814, -7.2372e-02, 1.2909e-02, 2.4735e-04, -2.1209e-04, 8.5756e-06, 2.0436e-06, -2.6824e-07, 1.2836e-08, -2.2863e-10),
    19: (-6.3821, -5.8536e-02, 1.7513e-02, -4.4001e-03, 8.9502e-04, -1.3033e-04, 1.2433e-05, -7.2482e-07, 2.3293e-08, -3.1592e-10),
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
