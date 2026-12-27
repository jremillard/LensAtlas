"""US11874443B2/embodiment-3: miniature camera lens, 7 elements, 5.488 mm, f/1.75. RayOptics
0.9.12.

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
EPD = 5.488 / 1.75
HALF_FIELD = 40.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.631, None),  # 1: stop
    (2.173, 0.868, (1.4866, 84.47)),
    (7.771, 0.082, None),
    (5.502, 0.294, (1.67, 19.39)),
    (4.149, 0.444, None),  # 5
    (124.774, 0.305, (1.67, 19.39)),
    (26.912, 0.26, None),
    (20.615, 0.477, (1.5444, 55.82)),
    (-22.126, 0.642, None),
    (3.611, 0.3, (1.5661, 37.71)),  # 10
    (2.518, 0.31, None),
    (2.955, 0.52, (1.5346, 55.69)),
    (-17.433, 0.569, None),
    (-42.251, 0.416, (1.5346, 55.69)),
    (2.156, 0.586, None),  # 15
    (0.0, 0.11, (1.5168, 64.21)),
    (0.0, 0.312, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.74438, 2.4006e-02, -4.9761e-02, 1.0079e-01, -1.1757e-01, 8.4969e-02, -3.7852e-02, 9.9444e-03, -1.3673e-03, 7.0387e-05),
    3: (-56.141, -1.3097e-02, 5.4893e-02, -1.0149e-01, 1.3103e-01, -1.1185e-01, 6.1563e-02, -2.1043e-02, 4.0845e-03, -3.4867e-04),
    4: (9.101, -2.2532e-02, 2.7703e-03, 5.6567e-02, -1.2071e-01, 1.3874e-01, -9.6735e-02, 4.058e-02, -9.3342e-03, 8.9263e-04),
    5: (5.4081, -1.5253e-02, 1.8978e-02, -1.7558e-02, 1.9952e-02, -1.7408e-02, 1.1892e-02, -6.0535e-03, 2.1282e-03, -3.2504e-04),
    6: (-98.725, -5.4893e-02, 7.1303e-02, -1.8796e-01, 3.089e-01, -3.2133e-01, 2.1043e-01, -8.3404e-02, 1.8207e-02, -1.6448e-03),
    7: (-99.9, -4.3074e-02, -1.8163e-03, 4.1445e-02, -9.7201e-02, 1.2019e-01, -8.637e-02, 3.6288e-02, -8.1265e-03, 7.373e-04),
    8: (-91.849, -3.923e-02, 3.2951e-02, -4.9555e-02, 3.1919e-02, -1.8104e-03, -1.0613e-02, 6.6747e-03, -1.6456e-03, 1.4701e-04),
    9: (-67.584, -4.4546e-02, 4.3575e-02, -7.1093e-02, 7.4648e-02, -5.5374e-02, 2.7961e-02, -9.0132e-03, 1.6567e-03, -1.2998e-04),
    10: (-99.9, -3.0507e-02, -2.0231e-02, 5.0569e-02, -4.409e-02, 2.0428e-02, -5.6547e-03, 9.3261e-04, -8.4201e-05, 3.2139e-06),
    11: (-26.927, -1.0063e-01, 4.6347e-02, -6.5985e-03, -4.5463e-03, 2.5472e-03, -5.8365e-04, 7.2519e-05, -4.8437e-06, 1.3749e-07),
    12: (-2.6268, -2.6456e-02, 8.4073e-04, -3.1144e-03, 1.0049e-03, -1.4682e-04, -6.5514e-06, 6.6472e-06, -9.0814e-07, 3.9064e-08),
    13: (-0.30956, 1.0162e-01, -5.3759e-02, 1.3422e-02, -1.9857e-03, 1.2972e-04, 8.1235e-06, -2.1567e-06, 1.4801e-07, -3.5779e-09),
    14: (85.405, -7.5076e-02, 2.0435e-02, -3.2006e-03, 3.8125e-04, -3.605e-05, 2.5009e-06, -1.1429e-07, 3.0145e-09, -3.4552e-11),
    15: (-7.5608, -5.4621e-02, 1.7615e-02, -4.3353e-03, 7.3585e-04, -8.1908e-05, 5.8099e-06, -2.5245e-07, 6.1295e-09, -6.3784e-11),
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
