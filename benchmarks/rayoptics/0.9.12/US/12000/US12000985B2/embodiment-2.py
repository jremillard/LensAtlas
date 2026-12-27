"""US12000985B2/embodiment-2: eight-element miniature camera lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 23.255

L1 = L5 = L8 = (1.5444, 55.82)
L2 = L4 = L6 = L7 = (1.67, 19.39)
L3 = (1.6153, 25.94)
FILTER = (1.5168, 64.17)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.434, None),
    (2.243, 0.768, L1, 0.19216, -4.9643e-04, 1.5224e-03, -7.4486e-04, 4.6128e-03, -8.8449e-03, 1.0042e-02, -6.3984e-03, 2.1913e-03, -3.1293e-04),
    (-13.995, 0.025, None, 59.839, -2.1455e-03, 6.6208e-02, -1.7695e-01, 2.7611e-01, -2.6484e-01, 1.5998e-01, -5.8003e-02, 1.0993e-02, -7.4746e-04),
    (-46.162, 0.334, L2, 99, 1.2555e-02, 2.0121e-02, -1.2611e-01, 2.3493e-01, -2.5189e-01, 1.6914e-01, -6.77e-02, 1.3976e-02, -9.8726e-04),
    (10.007, 0.05, None, -73.861, 6.4453e-02, -2.6325e-01, 4.5474e-01, -3.5925e-01, -1.0795e-01, 4.7174e-01, -3.9627e-01, 1.4829e-01, -2.148e-02),
    (4.739, 0.23, L3, -93.463, 6.7766e-02, -4.203e-01, 7.6673e-01, -5.8574e-01, -2.4374e-01, 8.8148e-01, -7.4799e-01, 2.9073e-01, -4.4513e-02),
    (2.123, 0.1, None, -13.713, 7.5628e-02, -3.7257e-02, -1.1034e-02, 6.7306e-02, -1.0262e-01, 1.3375e-01, -1.4138e-01, 8.9471e-02, -2.4482e-02),
    (2.773, 0.221, L4, -21.419, 1.0968e-02, 1.5679e-02, 1.9425e-01, -1.1071e+00, 2.2951e+00, -2.4933e+00, 1.5358e+00, -5.0066e-01, 6.4249e-02),
    (3.152, 0.056, None, -12.588, -7.3451e-03, -1.165e-01, 4.7251e-01, -1.2025e+00, 2.001e+00, -2.1216e+00, 1.4232e+00, -5.5222e-01, 9.4139e-02),
    (1715660.779, 0.241, L5, 99, 1.9233e-01, -2.9828e-01, 5.3349e-01, -5.3196e-01, 2.7479e-01, -1.3973e-01, 1.7783e-01, -1.379e-01, 3.7131e-02),
    (1898626.917, 0.611, None, -99.389, 1.3862e-01, -1.1565e-01, 1.6213e-01, -1.3199e-01, 5.7523e-02, -1.0039e-01, 1.6316e-01, -1.0802e-01, 2.5283e-02),
    (6.565, 0.427, L6, -9.603, 1.0161e-02, -1.0994e-02, 1.754e-02, -1.089e-02, -5.3951e-04, 6.7385e-03, -5.7912e-03, 2.3104e-03, -3.8525e-04),
    (-40.049, 1.156, None, 96.871, -5.8875e-03, -6.8778e-03, 1.2588e-02, -1.1071e-02, 7.997e-03, -4.7055e-03, 1.5474e-03, -1.3266e-04, -4.4189e-05),
    (-6.029, 0.83, L7, 14.599, -3.9721e-03, -3.5724e-02, 2.3406e-02, -1.1004e-02, 1.3669e-04, 3.1734e-03, -1.8324e-03, 4.1529e-04, -3.3342e-05),
    (23.484, 0.094, None, -99, 5.0558e-04, -3.0778e-02, 3.5517e-02, -2.4878e-02, 1.085e-02, -2.9384e-03, 4.811e-04, -4.3677e-05, 1.6887e-06),
    (3.77, 0.484, L8, -29.354, -5.7641e-02, -2.2494e-02, 5.3793e-02, -3.9973e-02, 1.6694e-02, -4.2249e-03, 6.4287e-04, -5.4251e-05, 1.9553e-06),
    (2.883, 0.3, None, -14.219, -6.4978e-02, 9.9596e-03, 6.6426e-03, -6.5411e-03, 2.7146e-03, -6.6062e-04, 9.7274e-05, -8.0546e-06, 2.8862e-07),
    (0.0, 0.21, FILTER),
    (0.0, 0.863, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=6.704 / 2.48)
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
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
