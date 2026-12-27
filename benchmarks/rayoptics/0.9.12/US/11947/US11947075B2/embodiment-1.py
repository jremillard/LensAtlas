"""US11947075B2/embodiment-1: miniature camera lens, 9 elements, 7.101 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.101 / 2
HALF_FIELD = 35.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.39, None),  # 1: stop
    (3.261, 0.98, (1.5444, 55.82)),
    (24.104, 0.041, None),
    (6.674, 0.264, (1.64, 23.54)),
    (3.465, 0.046, None),  # 5
    (3.806, 0.47, (1.5444, 55.82)),
    (6.386, 0.54, None),
    (-18.865, 1.369, (1.5444, 55.82)),
    (-24.569, 0.288, None),
    (13.896, 0.527, (1.5444, 55.82)),  # 10
    (27.078, 0.448, None),
    (-6.412, 0.311, (1.64, 23.54)),
    (-12.006, 0.036, None),
    (2.878, 0.476, (1.5444, 55.82)),
    (3.589, 0.606, None),  # 15
    (24.24, 1.334, (1.5444, 55.82)),
    (14.84, 0.134, None),
    (2.406, 0.464, (1.5346, 55.69)),
    (1.814, 0.65, None),
    (0.0, 0.11, (1.5168, 64.17)),  # 20
    (0.0, 0.107, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.12636, 1.2543e-03, -9.1743e-04, 4.3744e-04, -1.4996e-04, 9.3345e-06, -8.0543e-08, 5.4548e-08, -9.0555e-08, -4.4422e-09),
    3: (23.921, -1.886e-02, 8.7865e-03, -2.9424e-03, 5.6053e-04, -6.0057e-05, -1.4803e-06, 6.7034e-07, 3.599e-07, -1.0239e-07),
    4: (-19.165, -2.8802e-02, 1.2544e-02, -2.874e-03, 5.1324e-04, -5.4371e-05, 6.5809e-06, 1.0465e-07, 3.1539e-07, -1.3475e-07),
    5: (-14.012, 3.9517e-03, -1.3452e-03, 2.2944e-03, -9.1893e-04, 1.8696e-04, 1.6398e-05, -2.9021e-06, -7.3381e-07, -3.3269e-08),
    6: (-18.858, 2.1654e-02, -4.8635e-03, 9.2773e-04, -9.9225e-05, -1.0788e-05, 9.3903e-06, 1.6956e-06, 3.0245e-07, -2.1798e-07),
    7: (9.3508, -5.605e-03, 1.6534e-03, -7.3889e-04, -1.368e-06, -1.258e-05, -3.6869e-06, 1.8857e-06, 1.8377e-07, -1.4992e-07),
    8: (-130.05, -9.1895e-03, -7.3985e-04, 4.7084e-04, -1.8214e-04, 4.4759e-06, 7.9648e-06, -3.4677e-07, -4.1533e-07, 1.6668e-08),
    9: (-532.42, -1.1823e-02, 5.8399e-04, -8.4888e-05, 2.0613e-05, 2.9153e-06, 1.1645e-08, -9.195e-08, 7.6719e-09, 1.4864e-09),
    10: (-214.43, -3.8845e-03, -2.3797e-03, 7.1099e-05, 2.5771e-05, 2.6102e-07, 3.4939e-09, -1.6396e-08, 9.8368e-10, 6.4949e-10),
    11: (-1755.1, -1.4674e-02, 3.2036e-03, -8.2109e-04, -1.7471e-04, 1.0436e-04, -1.6182e-05, 8.0079e-07, 8.1986e-10, 3.7362e-10),
    12: (4.3673, -1.3793e-03, 5.7697e-03, -2.798e-03, 5.4713e-04, -5.5538e-05, 2.4847e-06, -1.9988e-09, -2.9919e-09, -1.7476e-09),
    13: (13.659, -9.5617e-03, 5.4796e-03, -1.9221e-03, 3.1724e-04, -2.6951e-05, 8.9036e-07, -4.3436e-09, 5.5606e-10, 1.3295e-10),
    14: (-4.6248, -1.5497e-02, 1.7602e-03, -5.3194e-04, 6.6444e-05, -6.1584e-06, 2.0979e-07, 3.3287e-09, 2.0502e-10, 3.6196e-12),
    15: (-4.1555, -1.0891e-02, 8.5204e-04, -1.5919e-04, 1.521e-05, -5.9725e-07, 7.9906e-09, 8.2046e-11, -9.1024e-13, -1.4198e-13),
    16: (-4.1555, -8.8309e-03, 1.0465e-03, -1.5988e-04, 1.4635e-05, -6.2487e-07, 7.2168e-09, 8.591e-11, 2.0501e-12, 3.8301e-14),
    17: (-4.1555, -4.3747e-03, 9.1565e-04, -1.6668e-04, 1.4733e-05, -6.1428e-07, 7.6242e-09, 9.4536e-11, 4.6762e-13, -8.8506e-14),
    18: (-4.7278, -3.7245e-02, 4.9091e-03, -3.6427e-04, 1.9344e-05, -7.6546e-07, 1.8388e-08, -2.0523e-10, 2.8922e-13, 1.4949e-14),
    19: (-3.629, -2.6346e-02, 4.2428e-03, -4.6519e-04, 3.2941e-05, -1.3968e-06, 3.2514e-08, -3.2873e-10, -3.089e-13, 1.9426e-14),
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
