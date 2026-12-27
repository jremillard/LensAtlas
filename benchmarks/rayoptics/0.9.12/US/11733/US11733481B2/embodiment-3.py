"""US11733481B2/embodiment-3: five-element telephoto lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 13.05

L1 = L3 = L5 = (1.5444, 55.82)
L2 = L4 = (1.67, 19.39)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.838, None),
    (3.376, 1.412, L1, -0.22607, 9.997e-04, 1.3906e-04, 5.277e-06, -1.0072e-04, 6.3869e-05, -1.7707e-05, 2.4398e-06, -1.5711e-07, 3.2362e-09),
    (-10.39, 0.03, None, -97.206, 3.8662e-02, -5.0976e-02, 3.551e-02, -1.4935e-02, 4.0344e-03, -7.1295e-04, 8.0562e-05, -5.3339e-06, 1.5862e-07),
    (6.825, 0.25, L2, -3.7686, 2.5683e-02, -2.0401e-02, -7.1421e-03, 1.9053e-02, -1.1965e-02, 3.8694e-03, -7.0682e-04, 6.9516e-05, -2.8732e-06),
    (3.379, 0.933, None, 1.4364, -1.81e-02, 2.7492e-02, -4.3165e-02, 3.5848e-02, -1.6196e-02, 3.9498e-03, -4.4086e-04, 2.3351e-06, 2.5478e-06),
    (-4.51, 1.269, L3, -0.30551, 1.3916e-02, 9.9785e-04, -3.1604e-03, 2.3725e-03, -7.3162e-04, -3.2981e-05, 8.451e-05, -2.1432e-05, 1.8127e-06),
    (-9.273, 3.61, None, -2.4756, 1.0224e-02, 8.0547e-04, -2.7072e-03, 2.7368e-03, -1.6797e-03, 6.4016e-04, -1.4863e-04, 1.9295e-05, -1.0767e-06),
    (-5.254, 0.452, L4, 4.1582, 7.0029e-03, -7.0453e-03, 1.3776e-02, -1.7076e-02, 1.1056e-02, -4.1768e-03, 9.2451e-04, -1.1121e-04, 5.6112e-06),
    (-6.096, 0.03, None, 4.5847, -1.1838e-01, 1.7476e-01, -1.4339e-01, 7.0666e-02, -2.1805e-02, 4.157e-03, -4.6098e-04, 2.5471e-05, -4.3868e-07),
    (153.302, 0.347, L5, -99.0, -2.1026e-01, 2.496e-01, -1.9613e-01, 9.9232e-02, -3.2568e-02, 6.8917e-03, -9.0669e-04, 6.7381e-05, -2.1587e-06),
    (15.362, 0.7, None, 19.466, -5.7325e-02, 3.1144e-02, -1.4174e-02, 4.7801e-03, -1.1034e-03, 1.6394e-04, -1.4678e-05, 6.9898e-07, -1.2839e-08),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 3.628, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=14.669 / 3.2)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == 1:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
