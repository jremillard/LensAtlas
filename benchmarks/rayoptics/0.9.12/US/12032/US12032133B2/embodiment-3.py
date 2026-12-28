"""US12032133B2/embodiment-3: miniature camera lens, 8 elements, 8.963 mm, f/2. RayOptics 0.9.12.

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
EPD = 8.963 / 2
HALF_FIELD = 21.125

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.775, None),  # 1: stop
    (3.29, 1.119, (1.5444, 55.82)),
    (-13.747, 0.085, None),
    (-12.163, 0.27, (1.64, 23.54)),
    (269.511, 0.07, None),  # 5
    (10.251, 0.791, (1.5444, 55.82)),
    (11.331, 0.07, None),
    (10.914, 0.354, (1.661, 20.53)),
    (4.712, 0.628, None),
    (24.485, 0.739, (1.64, 23.54)),  # 10
    (-16.535, 0.868, None),
    (-9.716, 0.483, (1.661, 20.53)),
    (-11.516, 0.364, None),
    (-6.349, 0.5, (1.5444, 55.82)),
    (-8.412, 0.39, None),  # 15
    (-18.729, 0.601, (1.5444, 55.82)),
    (7.673, 0.762, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.822, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.51496, -1.2605e-03, 7.8666e-05, 2.2327e-04, -1.4175e-04, 4.4676e-05, -6.7198e-06, 4.6917e-07, -2.0521e-08, 9.3014e-10),
    3: (-141.51, 1.6309e-02, -8.7064e-03, 5.9663e-03, -2.0158e-03, 4.0295e-04, -5.148e-05, 3.8111e-06, -1.6181e-07, 8.7851e-09),
    4: (-22.376, 2.9448e-02, -1.7397e-02, 1.1625e-02, -4.3172e-03, 9.6024e-04, -1.3188e-04, 9.6346e-06, -2.2104e-07, 2.2672e-10),
    5: (-989.07, 1.2177e-02, 2.7178e-03, 8.0594e-04, -7.8712e-04, 2.1722e-04, -3.1535e-05, 1.8624e-06, -9.2079e-08, 2.1393e-08),
    6: (15.917, 4.8186e-03, 1.5506e-02, -7.9192e-03, 2.6612e-03, -5.9701e-04, 8.1513e-05, -5.5398e-06, 4.0763e-07, -7.0149e-08),
    7: (30.365, -4.9936e-03, -5.875e-03, 4.5151e-03, -1.3896e-03, 3.0062e-04, -4.8118e-05, 1.2795e-06, -1.5685e-07, 1.232e-07),
    8: (-120.24, 3.2354e-03, -9.6239e-03, 1.0071e-02, -3.4805e-03, 6.1634e-04, -4.6506e-05, -1.3542e-05, 2.3834e-06, 1.5452e-07),
    9: (-15.055, 1.318e-02, 9.134e-04, 4.4956e-03, -1.8222e-03, 4.6052e-04, 4.5352e-05, -5.5204e-05, 4.8314e-06, 9.767e-07),
    10: (104.85, -6.7616e-03, -1.7313e-03, 1.7666e-03, -1.0698e-03, 6.325e-04, -2.0022e-04, 3.4469e-05, -2.4137e-06, -2.6295e-08),
    11: (64.977, -5.2509e-03, -2.1686e-03, -7.4829e-04, 5.7735e-04, -2.0964e-04, 6.1125e-05, -1.062e-05, 6.1464e-07, 4.0868e-08),
    12: (19.484, -8.0677e-03, -2.1041e-03, -9.8665e-05, -1.6424e-03, 1.0024e-03, -3.3171e-04, 5.5139e-05, 1.2632e-06, -9.0161e-07),
    13: (1.7413, -1.5645e-02, 5.5194e-03, -1.4997e-03, -5.2718e-04, 3.6224e-04, -9.2641e-05, 1.4448e-05, -1.7444e-06, 2.2237e-07),
    14: (4.8032, -8.3629e-03, -1.5942e-03, 3.7459e-03, -2.7092e-03, 9.8284e-04, -1.9063e-04, 1.519e-05, -8.9528e-07, 2.0992e-07),
    15: (-118.21, 3.315e-03, 3.9836e-03, -4.2404e-03, 1.4687e-03, -2.723e-04, 2.6543e-05, -1.193e-06, 3.7244e-08, -2.8012e-09),
    16: (35.03, -1.4549e-02, 4.6792e-03, -1.7768e-03, 3.4785e-04, -4.4505e-05, 3.9461e-06, -1.1951e-07, 6.3244e-10, -5.2791e-10),
    17: (-67.014, -2.3401e-02, 3.7029e-03, -8.401e-04, 1.1939e-04, -1.1757e-05, 7.5938e-07, -3.0535e-08, 9.2714e-10, 6.0844e-11),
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
