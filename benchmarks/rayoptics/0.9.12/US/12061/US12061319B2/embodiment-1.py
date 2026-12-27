"""US12061319B2/embodiment-1: eight-element 6.518 mm phone lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 42.0

B = (1.5444, 55.82)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.864, None),  # 1, stop
    (2.244, 0.891, (1.5267, 76.6), -0.12892, 1.9301e-03, -1.1385e-03, 5.015e-03, -7.7113e-03, 6.6606e-03,
     -3.4299e-03, 1.0411e-03, -1.7233e-04, 1.1823e-05),
    (5.221, 0.054, None, -15.815, -1.3388e-02, 3.4502e-02, -4.1295e-02, 3.6311e-02, -2.261e-02,
     9.4282e-03, -2.467e-03, 3.6135e-04, -2.2384e-05),
    (4.044, 0.26, (1.67, 19.39), -1.6797, -3.3795e-02, 4.4159e-02, -4.8224e-02, 4.6432e-02, -3.2079e-02,
     1.4743e-02, -4.1597e-03, 6.4298e-04, -4.1087e-05),
    (3.26, 0.275, None, -2.2144, -7.1298e-03, 2.1107e-02, -2.6211e-02, 3.7786e-02, -3.8148e-02,
     2.5769e-02, -1.0943e-02, 2.702e-03, -2.9708e-04),
    (6.794, 0.391, B, 15.386, -1.3439e-02, 9.1601e-03, -2.9092e-02, 5.6341e-02, -6.5219e-02,
     4.6758e-02, -2.0098e-02, 4.8049e-03, -4.8986e-04),
    (11.509, 0.336, None, 57.6, -1.4783e-02, 5.5003e-03, -1.5843e-02, 2.2841e-02, -1.9223e-02,
     9.4152e-03, -2.1779e-03, 4.3034e-05, 5.3444e-05),
    (37.785, 0.34, (1.5661, 37.71), 27.868, -2.9235e-02, 7.6349e-03, -2.7056e-02, 3.3994e-02, -2.9105e-02,
     1.5708e-02, -4.9986e-03, 8.0866e-04, -4.7288e-05),
    (38.787, 0.347, None, 99.0, -2.5196e-02, -1.0218e-02, 3.2383e-02, -6.252e-02, 6.558e-02,
     -4.1856e-02, 1.6127e-02, -3.4564e-03, 3.1687e-04),
    (25.456, 0.34, (1.6153, 25.94), -98.8, -4.0964e-02, -1.8182e-02, 4.8882e-02, -6.9214e-02, 5.9119e-02,
     -3.2471e-02, 1.1011e-02, -2.092e-03, 1.6987e-04),
    (16.101, 0.556, None, -89.011, -3.7322e-02, -5.9915e-03, 1.2423e-02, -1.0971e-02, 5.746e-03,
     -1.9568e-03, 4.2592e-04, -5.1875e-05, 2.6196e-06),
    (9.841, 0.45, (1.5661, 37.7), -38.934, 1.8363e-03, -1.2156e-02, 2.6982e-03, 5.7126e-04, -7.3893e-04,
     2.3305e-04, -3.3886e-05, 2.3782e-06, -6.5514e-08),
    (14.395, 0.349, None, -73.943, -2.034e-03, -2.1749e-02, 1.3661e-02, -5.0315e-03, 1.1181e-03,
     -1.4858e-04, 1.1504e-05, -4.7576e-07, 8.0438e-09),
    (4.532, 0.635, (1.5346, 55.69), -2.5077, -1.3345e-02, -2.3881e-02, 1.0282e-02, -2.1323e-03, 2.5912e-04,
     -1.8847e-05, 7.8749e-07, -1.6618e-08, 1.1996e-10),
    (9.772, 0.642, None, 0.899, 3.3411e-03, -2.4784e-02, 1.0312e-02, -2.165e-03, 2.6234e-04,
     -1.9038e-05, 8.1891e-07, -1.9304e-08, 1.9248e-10),
    (-6.388, 0.462, B, -11.179, -8.9632e-02, 3.5334e-02, -7.5659e-03, 9.9691e-04, -8.3594e-05,
     4.4872e-06, -1.4973e-07, 2.8345e-09, -2.3288e-11),
    (4.333, 0.3, None, -27.864, -6.8374e-02, 2.7116e-02, -6.0941e-03, 8.247e-04, -6.9597e-05,
     3.6768e-06, -1.1794e-07, 2.0979e-09, -1.5873e-11),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.354, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=6.518 / 1.8)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 1:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
try:
    ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
    height = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    height = float("nan")
print(json.dumps({"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": height}))
