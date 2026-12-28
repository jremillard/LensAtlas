"""US11624894B2/table-17: miniature camera lens, 7 elements, 4.328 mm, f/1.48. RayOptics 0.9.12.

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
EPD = 4.328 / 1.48
HALF_FIELD = 38.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.68, None),  # 1: stop
    (1.808, 1.001, (1.5267, 65.62)),
    (5.023, 0.133, None),
    (4.871, 0.25, (1.6495, 21.82)),
    (3.661, 0.308, None),  # 5
    (8.262, 0.259, (1.5444, 55.95)),
    (20.162, 0.119, None),
    (-87.828, 0.3, (1.5444, 55.95)),
    (21.269, 0.251, None),
    (3.643, 0.305, (1.6153, 25.96)),  # 10
    (2.642, 0.164, None),
    (2.625, 0.552, (1.5444, 55.95)),
    (-7.066, 0.359, None),
    (28.359, 0.347, (1.5352, 56.11)),
    (1.595, 0.309, None),  # 15
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.17467, -3.2639e-03, 2.2115e-02, -4.7438e-02, 6.187e-02, -4.7136e-02, 1.9753e-02, -3.6225e-03, -1.0481e-04, 8.1301e-05),
    3: (-8.4443, -4.3981e-02, 2.2905e-02, -4.7457e-02, 1.0318e-01, -1.3533e-01, 1.0733e-01, -5.1882e-02, 1.4099e-02, -1.6487e-03),
    4: (8.4122, -1.1305e-01, 5.56e-02, -1.0672e-01, 3.3287e-01, -5.2062e-01, 4.6627e-01, -2.4736e-01, 7.2884e-02, -9.1723e-03),
    5: (-4.5477, -4.0745e-02, -3.0575e-02, 3.3331e-01, -1.0489e+00, 2.202e+00, -2.8963e+00, 2.2854e+00, -9.9002e-01, 1.8191e-01),
    6: (-89.9, 2.8363e-02, -1.1258e-01, 2.8537e-01, -8.6229e-01, 1.6974e+00, -2.138e+00, 1.6387e+00, -7.0413e-01, 1.3125e-01),
    7: (-97.877, 4.0065e-02, -2.045e-01, 4.7622e-01, -8.9985e-01, 1.1286e+00, -9.299e-01, 4.7924e-01, -1.394e-01, 1.7744e-02),
    8: (105.2, -4.9723e-02, -9.7286e-02, 1.0392e-01, 1.7232e-02, -1.8609e-01, 2.661e-01, -1.746e-01, 5.4801e-02, -6.6867e-03),
    9: (-99.1, -8.9942e-02, 2.6086e-03, -4.8442e-02, 8.4387e-02, -8.4783e-02, 7.1859e-02, -3.7843e-02, 1.0184e-02, -1.0824e-03),
    10: (-16.968, -1.0778e-01, 2.2603e-01, -3.3978e-01, 3.4863e-01, -2.7184e-01, 1.4787e-01, -5.0457e-02, 9.4434e-03, -7.2911e-04),
    11: (-5.5967, -1.8625e-01, 1.4955e-01, -2.876e-02, -6.4241e-02, 5.8044e-02, -2.2158e-02, 4.2619e-03, -3.7441e-04, 9.3053e-06),
    12: (-7.2205, 1.9034e-02, -1.3985e-01, 1.5048e-01, -9.8193e-02, 3.3524e-02, -5.6632e-03, 3.9633e-04, 6.183e-07, -9.1396e-07),
    13: (2.2756, 1.572e-01, -1.8467e-01, 1.2421e-01, -6.0135e-02, 1.8688e-02, -3.494e-03, 3.7727e-04, -2.161e-05, 5.0746e-07),
    14: (93.484, -2.7765e-01, 1.4644e-01, -4.7794e-02, 1.1939e-02, -2.2067e-03, 2.7675e-04, -2.1679e-05, 9.4524e-07, -1.7404e-08),
    15: (-10.018, -1.3926e-01, 7.037e-02, -2.5992e-02, 6.866e-03, -1.2381e-03, 1.4353e-04, -9.9936e-06, 3.7537e-07, -5.8155e-09),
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
