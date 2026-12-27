"""US11237367B2/embodiment-3: seven-element miniature lens. RayOptics 0.9.12."""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 40.925
EPD = 6.765 / 1.9

L1 = L4 = L6 = (1.545, 55.81)
L2 = L3 = (1.67, 19.39)
L5 = (1.5661, 37.71)
L7 = (1.5346, 55.69)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.694, None),
    (2.594, 0.881, L1, 0.0, -1.1446e-03, 7.5057e-03, -1.3972e-02, 1.7145e-02, -1.321e-02, 6.36e-03, -1.849e-03, 2.9601e-04, -2.0013e-05),
    (16.831, 0.109, None, 0.0, 7.9155e-03, -1.3554e-02, 1.9575e-02, -1.7942e-02, 1.0258e-02, -3.5002e-03, 6.3062e-04, -3.726e-05, -2.2784e-06),
    (30.601, 0.24, L2, 0.0, 2.1913e-02, -2.6961e-02, 4.1883e-02, -4.3674e-02, 2.9546e-02, -1.2551e-02, 3.187e-03, -4.269e-04, 2.1626e-05),
    (7.416, 0.594, None, 0.0, 2.0862e-02, -1.7253e-02, 2.2299e-02, -1.1042e-02, -8.5167e-03, 1.6045e-02, -9.7585e-03, 2.7714e-03, -3.0833e-04),
    (-20.188, 0.373, L3, 0.0, -1.0748e-02, 2.4264e-03, -2.893e-02, 5.8711e-02, -6.3851e-02, 4.1356e-02, -1.5938e-02, 3.3946e-03, -3.0827e-04),
    (-61.56, 0.147, None, 0.0, -1.0367e-02, -3.2811e-03, -4.3459e-03, 9.3502e-03, -8.0876e-03, 4.356e-03, -1.4946e-03, 3.0623e-04, -2.7697e-05),
    (39.178, 0.649, L4, 0.0, -1.7417e-02, 1.6941e-02, -4.8895e-02, 6.4357e-02, -5.0879e-02, 2.4956e-02, -7.443e-03, 1.2342e-03, -8.6644e-05),
    (-35.605, 0.589, None, 0.0, -2.0599e-02, 6.1529e-03, -6.7986e-03, 3.0121e-03, -4.8647e-04, -1.7638e-04, 1.0463e-04, -2.055e-05, 1.5129e-06),
    (7.528, 0.448, L5, 0.0, -4.4326e-02, 2.356e-02, -1.0831e-02, 2.8904e-03, -4.0668e-04, 1.0688e-06, 9.5626e-06, -1.4868e-06, 7.8958e-08),
    (5.335, 0.43, None, 0.0, -7.5579e-02, 3.4416e-02, -1.1988e-02, 2.7291e-03, -3.823e-04, 3.1153e-05, -1.2754e-06, 1.2755e-08, 4.4018e-10),
    (2.993, 0.725, L6, -1.0, -3.5149e-02, 1.8861e-03, 4.4388e-04, -2.4021e-04, 2.7936e-05, 2.408e-06, -8.0627e-07, 6.6392e-08, -1.8773e-09),
    (6.91, 1.095, None, 0.0, 7.4826e-03, -1.2017e-02, 4.0289e-03, -8.8686e-04, 1.2698e-04, -1.154e-05, 6.4285e-07, -2.0061e-08, 2.6885e-10),
    (-14.614, 0.545, L7, 0.0, -4.6921e-02, 6.5425e-03, -4.7999e-04, 4.6638e-05, -5.4474e-06, 4.1286e-07, -1.7739e-08, 4.0245e-10, -3.7752e-12),
    (4.253, 0.305, None, -0.29013, -4.891e-02, 9.0026e-03, -1.4798e-03, 1.804e-04, -1.4645e-05, 7.5065e-07, -2.3241e-08, 3.9719e-10, -2.8898e-12),
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.56, None),
]  # fmt: skip


def build():
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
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
    return opm


lens = build()
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
try:
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    out["ih"] = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    out["ih"] = math.nan
print(json.dumps(out))
