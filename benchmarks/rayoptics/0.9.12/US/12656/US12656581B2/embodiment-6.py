"""US12656581B2/embodiment-6: seven-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 85.0

L1 = (1.62, 60.3)
L2 = L4 = L6 = (1.545, 56.0)
L3 = (1.774, 49.6)
L5 = (1.671, 19.2)
L7 = (1.535, 55.6)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A22
    (12.292, 0.513, L1),
    (2.389, 2.25, None),
    (-2.443, 1.025, L2, -0.01281, 2.7255e-02, -7.3438e-04, 2.4339e-03, -1.6974e-03, 6.131e-04, -1.398e-04, 2.2407e-05, -2.3315e-06, 1.163e-07, 0),
    (-5.382, 0.034, None, 2.161, 1.3296e-02, 4.8378e-02, -6.4188e-02, 6.1502e-02, -3.9534e-02, 1.5618e-02, -3.6032e-03, 4.4482e-04, -2.2638e-05, 0),
    (3.045, 1.084, L3, -0.09512, -1.2779e-02, 4.3951e-02, -6.3787e-02, 6.8364e-02, -4.7897e-02, 1.9324e-02, -4.0386e-03, 3.3802e-04, 0, 0),
    (-7.651, 0.545, None, -5.4664, 1.0135e-02, -1.1814e-03, 1.0907e-02, -2.0935e-02, 1.5603e-02, -5.2638e-03, 6.6778e-04, 0, 0, 0),
    (0.0, 0.135, None),
    (5.537, 0.642, L4, 20.452, -8.6937e-02, 1.6033e+00, -1.982e+01, 1.3929e+02, -6.1533e+02, 1.7081e+03, -2.8943e+03, 2.7276e+03, -1.0942e+03, 0),
    (-1.564, 0.04, None, -2.3675, 2.697e-01, -3.3361e+00, 1.7519e+01, -6.2931e+01, 1.4757e+02, -2.2162e+02, 2.0506e+02, -1.078e+02, 2.5209e+01, 0),
    (-1.71, 0.28, L5, -20.65, -1.8334e-01, -1.0426e+00, 6.5853e+00, -1.8708e+01, 2.7368e+01, -9.0422e+00, -2.9533e+01, 3.9742e+01, -1.5308e+01, 0),
    (-10.825, 0.361, None, 85.651, 7.7855e-02, -6.2531e-01, 2.9921e+00, -8.1343e+00, 1.4984e+01, -1.831e+01, 1.4189e+01, -6.3368e+00, 1.2484e+00, 0),
    (4.365, 0.35, L6, -36.308, 4.495e-02, -1.5343e-01, 2.2688e-01, -2.2468e-01, 1.524e-01, -7.1427e-02, 2.064e-02, -2.8427e-03, 0, 0),
    (-16.137, 0.597, None, 100.46, 4.5857e-03, 7.2181e-03, -2.114e-02, 3.5692e-02, -2.3983e-02, 6.9879e-03, -7.5158e-04, 0, 0, 0),
    (3.571, 0.35, L7, -94.57, -2.1667e-01, -1.953e-01, 5.9363e-01, -7.3365e-01, 5.737e-01, -3.0356e-01, 1.1011e-01, -2.6353e-02, 3.7298e-03, -2.3466e-04),
    (1.426, 0.383, None, -6.1226, -2.1013e-01, 1.2768e-01, -5.508e-02, 1.3994e-02, -1.953e-03, 2.5411e-04, -1.0557e-04, 3.2279e-05, -4.5337e-06, 2.369e-07),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2, None),
]  # fmt: skip


def build(rows, stop, epd, angle=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=angle > 45
    )
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


lens = build(ROWS, 7, 1.74 / 2.32, HALF_FIELD)
out = {"f": focal_length(lens)}
for number, first in enumerate((0, 2, 4, 7, 9, 11, 13), start=1):  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 1, 0.1))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
