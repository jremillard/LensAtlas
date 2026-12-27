"""US11822058B2/example-1: six-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 74.9

L1 = L4 = (1.544, 55.93)
L2 = (1.671, 19.24)
L3 = L6 = (1.535, 55.69)
L5 = (1.661, 20.37)
FILTER = (1.517, 64.2)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16
    (0.0, 0.2965, L1, 0.0, 2.451649e-02, -4.17504e-03, 5.196115e-03, -1.266216e-03, -3.977811e-03, 3.468831e-03, -7.622475e-04),
    (0.8439, 0.4986, None, 0.0, 8.076241e-02, 8.080015e-01, -2.39709e+00, 2.75474e+00, 1.990203e+01, -4.17964e+01, -1.582544e+01),
    (23.521, 0.2113, L2, 0.0, -8.789706e-01, -2.210783e+00, 7.390808e+00, -1.205394e+01, -2.328998e+01, 8.983577e+01, 6.051289e+01),
    (-13.5835, 0.0099, None, 0.0, -4.551724e-01, -5.059716e-01, -7.874408e-02, 2.139074e+01, -6.612154e+01, -3.725776e+01, 3.631082e+02),
    (0.0, 0.0162, None),  # 5, stop
    (-454.0527, 0.41, L3, 0.0, 4.616579e-01, 3.347414e-01, -1.443685e+00, -1.270886e+00, 9.819865e+00, 2.201802e+00, -2.227086e+01),
    (-1.172, 0.02, None, 0.0, 7.363679e-02, -1.21112e-01, 1.476578e+00, -3.350538e+00, 8.608011e-01, 1.538152e+00, 1.361522e+01),
    (1.6368, 0.5863, L4, 0.0, -3.135213e-02, 1.492622e-01, -5.94315e-01, 9.901759e-01, -4.002359e-01, -6.400555e-02, 3.3e-01),
    (-1.5977, 0.1345, None, 0.0, -1.848025e-01, 2.329788e-01, 2.821754e-01, -4.184566e-01, 1.387003e-01, 1.123875e-01, 2.459459e-01),
    (-1.5211, 0.3179, L5, 0.0, -1.269748e-01, 8.026448e-02, -4.213837e-01, 9.49198e-01, -7.996289e-01, -3.362293e-01, -1.932866e-01),
    (12.9797, 0.2514, None, 0.0, 1.542528e-01, 1.289231e-01, -1.025661e-01, -6.16869e-02, -6.348498e-02, 7.15238e-02, 3.59839e-02),
    (1.846, 0.5399, L6, 0.0, -3.228909e-01, 2.021077e-01, -9.852645e-02, 6.143182e-02, -4.082142e-02, 1.83076e-03, 4.603349e-03),
    (1.8022, 0.2, None, 0.0, -2.596074e-01, 9.503581e-02, -3.118325e-02, 5.480682e-03, -1.922936e-03, 8.650699e-05, 2.420641e-05),
    (0.0, 0.11, FILTER),
    (0.0, 0.6032, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.51 / 2.44)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 5:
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
print(json.dumps({"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}))
