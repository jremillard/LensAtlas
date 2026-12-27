"""US12379577B2/example-5: seven-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 48.4

L1 = L2 = L5 = (1.535, 55.69)
L3 = (1.671, 19.24)
L4 = (1.661, 20.37)
L6 = (1.588, 28.36)
L7 = (1.567, 37.4)
FILTER = (1.517, 64.2)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.523, None),
    (2.7725, 0.7359, L1, -1.178965, 5.966373e-04, 5.895645e-03, -8.700618e-03, 6.695309e-03, -3.459317e-03, 1.122956e-03, -2.261188e-04, 2.621862e-05, -1.346191e-06),
    (6.4046, 0.3902, None, 0.0, -1.041809e-03, -1.160398e-02, 1.648321e-02, -1.644277e-02, 1.000727e-02, -3.801403e-03, 8.88995e-04, -1.15357e-04, 6.173114e-06),
    (23.4403, 0.7458, L2, 0.0, -1.459837e-02, 2.820345e-02, -4.658878e-02, 4.769912e-02, -3.061347e-02, 1.246766e-02, -3.099676e-03, 4.262961e-04, -2.495768e-05),
    (-10.3073, 0.045, None, 0.0, -3.089106e-02, 3.101863e-02, -4.877891e-02, 5.55846e-02, -4.05686e-02, 1.842721e-02, -5.051271e-03, 7.649141e-04, -4.912054e-05),
    (-13.3126, 0.36, L3, 0.0, -2.439832e-02, 2.862519e-02, -4.964618e-02, 6.245667e-02, -4.981089e-02, 2.461838e-02, -7.302043e-03, 1.195946e-03, -8.311905e-05),
    (-26.0691, 0.8351, None, 0.0, 3.512737e-03, -2.597532e-02, 6.327811e-02, -8.521203e-02, 7.012961e-02, -3.591729e-02, 1.120888e-02, -1.949846e-03, 1.453566e-04),
    (-14.7058, 0.6693, L4, 0.0, 1.428453e-02, -5.296348e-02, 6.909151e-02, -5.788833e-02, 3.100665e-02, -1.070819e-02, 2.307243e-03, -2.825731e-04, 1.498808e-05),
    (-11.1536, 0.5382, None, 0.0, 1.362805e-02, -1.71031e-02, 8.889205e-03, -3.206481e-03, 7.61312e-04, -1.134958e-04, 9.879995e-06, -4.319824e-07, 6.070789e-09),
    (-21.8979, 0.69, L5, 0.0, 5.524405e-02, -3.342827e-02, 1.029125e-02, -2.329567e-03, 3.660914e-04, -3.735237e-05, 2.322543e-06, -7.834733e-08, 1.064534e-09),
    (-21.8957, 0.274, None, 0.0, 7.0645e-02, -2.920917e-02, 6.828095e-03, -1.070334e-03, 1.141296e-04, -8.109386e-06, 3.647575e-07, -9.345789e-09, 1.035763e-10),
    (13.7523, 0.7209, L6, 0.0, 1.419599e-02, -9.565644e-03, 1.930813e-03, -2.1345e-04, 1.446454e-05, -6.166604e-07, 1.617942e-08, -2.396458e-10, 1.541931e-12),
    (9.4161, 0.2294, None, 0.0, 6.600608e-03, -5.94269e-03, 1.222499e-03, -1.371951e-04, 9.515232e-06, -4.188048e-07, 1.139305e-08, -1.746502e-10, 1.153291e-12),
    (14.4752, 0.795, L7, 0.0, -2.542088e-02, 6.232078e-03, -8.159655e-04, 6.554701e-05, -3.385167e-06, 1.12098e-07, -2.289976e-09, 2.620371e-11, -1.282937e-13),
    (3.1942, 0.3663, None, -10.10917, -1.897845e-02, 3.550929e-03, -3.994329e-04, 2.837364e-05, -1.294916e-06, 3.762496e-08, -6.697565e-10, 6.643085e-12, -2.809372e-14),
    (0.0, 0.15, FILTER),
    (0.0, 0.7491, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=7.16 / 1.94)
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
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": height}
print(json.dumps(out))
