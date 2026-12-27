"""US12099169B2/embodiment-3: six-element wide-angle lens. RayOptics 0.9.12."""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618
HALF_FIELD = 57.61

L1 = L3 = L5 = (1.5444, 55.82)
L2 = L4 = (1.67, 19.39)
L6 = (1.5661, 37.71)
FILTER = (1.5168, 64.17)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -1.937, None),
    (-2.177, 0.619, L1, -17.384, 1.1211e-01, -6.1224e-02, 2.7896e-02, -9.3201e-03, 2.193e-03, -3.4365e-04, 3.3308e-05, -1.7239e-06, 3.2855e-08),
    (-23.786, 0.595, None, -30.007, 3.6588e-01, -3.7315e-01, 5.1595e-01, -6.4789e-01, 6.1541e-01, -4.0178e-01, 1.676e-01, -3.9809e-02, 4.0524e-03),
    (1.986, 0.397, L2, -1.0321, 7.6684e-02, -3.0387e-01, 8.9341e-01, -2.4062e+00, 4.3579e+00, -5.0678e+00, 3.6147e+00, -1.4296e+00, 2.3916e-01),
    (2.524, 0.327, None, -0.97977, 7.6437e-02, -4.0001e-01, 2.2296e+00, -9.6452e+00, 2.8579e+01, -5.5491e+01, 6.6739e+01, -4.4704e+01, 1.2666e+01),
    (3.301, 0.826, L3, 0.0, 4.0267e-03, 2.3589e-02, -1.344e+00, 1.2915e+01, -7.2451e+01, 2.4031e+02, -4.7251e+02, 5.0797e+02, -2.3169e+02),
    (-2.904, 0.154, None, 6.9074, -1.9389e-01, 1.8309e-01, -1.2247e+00, 5.8967e+00, -1.7442e+01, 3.1223e+01, -3.3985e+01, 2.0854e+01, -5.601e+00),
    (175000.0, 0.35, L4, 0.0, -3.4159e-01, 5.9229e-01, -3.5037e+00, 1.3527e+01, -3.2175e+01, 4.7872e+01, -4.3772e+01, 2.2288e+01, -4.7658e+00),
    (7.159, 0.165, None, 0.0, -1.1537e-01, 1.2484e-01, -5.2545e-01, 1.3815e+00, -1.9576e+00, 1.6425e+00, -8.2454e-01, 2.2288e-01, -2.6869e-02),
    (-11.342, 0.864, L5, 0.0, 1.0298e-01, -5.9899e-02, -1.5879e-01, 4.6328e-01, -5.7822e-01, 4.1804e-01, -1.8328e-01, 4.5734e-02, -5.0503e-03),
    (-1.013, 0.06, None, -5.8792, -1.2384e-01, 2.8717e-01, -3.999e-01, 4.1407e-01, -2.7716e-01, 1.1402e-01, -2.8043e-02, 3.7939e-03, -2.176e-04),
    (1.523, 0.361, L6, -8.7515, -5.4236e-02, -1.1523e-02, 1.9686e-02, -7.7541e-03, 1.562e-03, -1.779e-04, 1.1162e-05, -3.2874e-07, 2.4273e-09),
    (0.711, 0.973, None, -4.1811, -7.0868e-02, 2.7135e-02, -8.5938e-03, 2.1185e-03, -3.7201e-04, 4.223e-05, -2.8436e-06, 9.5675e-08, -8.9065e-10),
    (0.0, 0.21, FILTER),
    (0.0, 0.4, None),
]  # fmt: skip


def build(rows, epd, angle):
    """The stop is the first surface."""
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
        if i == 1:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


lens = build(ROWS, 2.172 / 2.2, HALF_FIELD)
out = {"f": focal_length(lens)}
for number in range(1, 7):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 0.1, 1.0))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
try:
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    out["ih"] = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    out["ih"] = math.nan
print(json.dumps(out))
