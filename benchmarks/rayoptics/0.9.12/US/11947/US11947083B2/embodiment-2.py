"""US11947083B2/embodiment-2: miniature camera lens, 9 elements, 6.746 mm, f/2. RayOptics 0.9.12.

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
EPD = 6.746 / 2
HALF_FIELD = 41.115

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.369, None),  # 1: stop
    (3.289, 0.285, (1.5444, 55.82)),
    (2.351, 0.03, None),
    (2.119, 0.758, (1.5444, 55.82)),
    (30.221, 0.063, None),  # 5
    (7.48, 0.203, (1.6359, 23.82)),
    (3.827, 0.712, None),
    (-14.777, 0.477, (1.5444, 55.82)),
    (-7.003, 0.035, None),
    (-15.799, 0.651, (1.6153, 25.94)),  # 10
    (22.056, 0.186, None),
    (-149.063, 0.794, (1.5444, 55.82)),
    (-12.687, 0.368, None),
    (4.375, 0.452, (1.5346, 55.69)),
    (20.874, 0.596, None),  # 15
    (3.356, 0.315, (1.5661, 37.71)),
    (2.795, 1.068, None),
    (-14.039, 0.793, (1.545, 55.81)),
    (4.688, 0.256, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.345, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.451, -7.17e-03, 6.0388e-03, -4.8685e-03, 2.4744e-03, -9.1716e-04, 2.4869e-04, -4.3852e-05, 3.9301e-06, -9.8677e-08),
    3: (-4.7911, -6.7755e-02, 6.4531e-02, -5.5774e-02, 3.9778e-02, -2.1102e-02, 7.8777e-03, -1.9341e-03, 2.7723e-04, -1.7443e-05),
    4: (0.27366, -9.9313e-02, 6.683e-02, -5.8101e-02, 4.3874e-02, -2.5973e-02, 1.0939e-02, -3.0484e-03, 4.9778e-04, -3.6261e-05),
    5: (18.788, 4.7689e-03, -3.8828e-03, 3.9849e-03, -5.77e-03, 5.5234e-03, -3.083e-03, 1.0172e-03, -1.881e-04, 1.5132e-05),
    6: (-78.23, -4.0145e-04, -1.8239e-03, 9.4973e-03, -1.0804e-02, 8.2472e-03, -4.0375e-03, 1.2196e-03, -2.1084e-04, 1.6093e-05),
    7: (2.7484, -2.9148e-02, 1.5616e-02, -4.0235e-03, -2.4911e-03, 4.586e-03, -3.1951e-03, 1.2256e-03, -2.5242e-04, 2.1683e-05),
    8: (70.294, -7.5464e-03, -3.9849e-03, -2.1485e-03, 3.2271e-03, -2.4066e-03, 9.378e-04, -1.3315e-04, -9.1022e-06, 3.403e-06),
    9: (13.239, 9.3849e-03, -4.5502e-02, 3.8486e-02, -2.1798e-02, 7.9389e-03, -1.5525e-03, 1.0398e-04, 8.6088e-06, -8.339e-07),
    10: (66.374, -6.2208e-03, -3.6662e-02, 3.3366e-02, -1.8079e-02, 5.7246e-03, -5.6079e-04, -2.1161e-04, 6.7238e-05, -5.5693e-06),
    11: (28.268, -3.0738e-02, 3.5066e-03, 5.7298e-04, -7.6433e-04, 2.8344e-04, -3.5726e-05, -2.3642e-06, 9.6346e-07, -6.4529e-08),
    12: (200.0, -2.9112e-02, 1.0328e-02, -2.0139e-03, -2.5779e-04, 2.7001e-04, -6.4932e-05, 7.464e-06, -4.1742e-07, 8.7881e-09),
    13: (-84.261, -5.6839e-02, 2.4161e-02, -8.2648e-03, 2.1611e-03, -4.1441e-04, 5.3884e-05, -4.3651e-06, 2.0906e-07, -5.0077e-09),
    14: (-2.6653, -2.1258e-02, 1.1827e-02, -5.0068e-03, 1.0699e-03, -1.2821e-04, 6.6429e-06, 2.5184e-07, -5.7878e-08, 2.6706e-09),
    15: (-17.603, 1.9499e-02, -3.1313e-03, -7.6004e-04, 1.8431e-04, 3.1405e-06, -5.506e-06, 7.7736e-07, -4.6511e-08, 1.0589e-09),
    16: (-2.067, -2.4552e-02, -2.1681e-04, -3.7973e-04, 3.5075e-04, -1.103e-04, 1.7345e-05, -1.4372e-06, 5.9838e-08, -9.8231e-10),
    17: (-4.9135, -9.9146e-03, -5.7759e-03, 1.9161e-03, -3.4145e-04, 3.5293e-05, -1.8835e-06, 3.4203e-08, 8.4479e-10, -3.1772e-11),
    18: (-4.0921, -2.5728e-02, 2.8887e-03, -1.3614e-04, 6.3694e-06, -4.9234e-07, 2.5606e-08, -6.2221e-10, 4.6531e-12, 2.7473e-14),
    19: (-1.5775, -2.4883e-02, 3.165e-03, -2.2516e-04, 5.159e-06, 4.412e-07, -4.2708e-08, 1.6088e-09, -2.945e-11, 2.1442e-13),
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
