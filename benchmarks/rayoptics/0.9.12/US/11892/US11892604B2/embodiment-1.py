"""US11892604B2/embodiment-1: miniature camera lens, 8 elements, 8.145 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.145 / 2.4
HALF_FIELD = 21.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.494, None),  # 1: stop
    (2.911, 1.041, (1.5444, 55.82)),
    (-9.892, 0.08, None),
    (98.924, 0.318, (1.661, 20.53)),
    (-37.28, 0.074, None),  # 5
    (-13.146, 0.438, (1.5444, 55.82)),
    (-15.252, 0.102, None),
    (-4.069, 0.293, (1.64, 23.54)),
    (8.548, 0.111, None),
    (2.293, 0.821, (1.5661, 37.71)),  # 10
    (2.101, 1.342, None),
    (170.205, 0.585, (1.5444, 55.82)),
    (-8.962, 0.31, None),
    (-5.655, 0.784, (1.661, 20.53)),
    (-4.425, 0.486, None),  # 15
    (5.129, 0.482, (1.5346, 55.69)),
    (2.539, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.788, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.25292, -3.643e-04, 1.0115e-04, -3.233e-04, 5.0151e-04, -4.634e-04, 2.656e-04, -8.8074e-05, 1.5937e-05, -1.1759e-06),
    3: (-57.889, 1.2542e-02, -2.461e-02, 3.3615e-02, -2.9647e-02, 1.8246e-02, -7.6445e-03, 2.0578e-03, -3.1618e-04, 2.0836e-05),
    4: (-192.21, 2.1447e-02, -4.1089e-02, 4.7218e-02, -4.1556e-02, 2.8331e-02, -1.4018e-02, 4.5137e-03, -8.2315e-04, 6.3622e-05),
    5: (90.366, 2.4397e-02, -4.7843e-02, 4.3243e-02, -2.6018e-02, 1.4236e-02, -7.6492e-03, 2.9789e-03, -6.4388e-04, 5.6693e-05),
    6: (-94.164, 5.6894e-03, -3.0735e-02, 3.8185e-02, -2.0097e-02, 3.2379e-03, 2.3614e-03, -1.7015e-03, 4.6217e-04, -4.8115e-05),
    7: (53.392, -3.8361e-02, 1.5464e-02, 1.2426e-02, -2.1753e-02, 1.4919e-02, -3.9708e-03, -7.7379e-04, 6.8185e-04, -1.0868e-04),
    8: (-14.491, 5.6886e-02, -2.9908e-02, -6.5326e-03, 3.3063e-02, -3.587e-02, 2.4227e-02, -1.0869e-02, 2.8852e-03, -3.3237e-04),
    9: (30.569, 1.5383e-02, 1.3393e-01, -3.1166e-01, 4.5485e-01, -4.5534e-01, 3.1216e-01, -1.3949e-01, 3.6424e-02, -4.1956e-03),
    10: (-12.903, 1.4938e-02, 5.3446e-02, -1.3561e-01, 2.0981e-01, -2.1333e-01, 1.4468e-01, -6.2889e-02, 1.5828e-02, -1.749e-03),
    11: (-7.166, 6.8784e-02, -4.8768e-02, 5.247e-02, -5.7909e-02, 5.5113e-02, -3.8253e-02, 1.7456e-02, -4.6325e-03, 5.4049e-04),
    12: (-200.0, 6.3752e-03, -1.9608e-02, 2.3559e-02, -1.9994e-02, 1.1341e-02, -4.2408e-03, 1.0031e-03, -1.36e-04, 8.0103e-06),
    13: (-0.47187, 6.0067e-02, -8.3078e-02, 7.0978e-02, -4.1983e-02, 1.6856e-02, -4.4866e-03, 7.5468e-04, -7.2474e-05, 3.0115e-06),
    14: (-57.082, 4.5403e-02, -7.2108e-02, 5.208e-02, -2.5636e-02, 8.4302e-03, -1.8169e-03, 2.4531e-04, -1.8881e-05, 6.4231e-07),
    15: (-0.25466, 5.2193e-02, -5.125e-02, 2.9315e-02, -1.1796e-02, 3.2847e-03, -6.2162e-04, 7.6472e-05, -5.5289e-06, 1.7863e-07),
    16: (-20.652, -3.462e-02, 1.9234e-03, 2.6671e-03, -1.0728e-03, 2.2069e-04, -2.7145e-05, 1.9933e-06, -8.0576e-08, 1.3781e-09),
    17: (-10.936, -2.9433e-02, 5.2558e-03, -9.3757e-04, 2.0119e-04, -4.0918e-05, 5.8801e-06, -4.9943e-07, 2.2362e-08, -4.1297e-10),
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
