"""US11796766B2/example-5: seven-element miniature lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 39.5
EPD = 4.8 / 1.6

L1 = L3 = L5 = (1.5445, 55.98)
L2 = (1.6612, 20.37)
L4 = (1.6709, 19.48)
L6 = L7 = (1.5348, 55.66)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A20
    (0.0, -0.42, None),
    (2.4027, 0.7104, L1, 0.0, -4.47779e-03, 7.62599e-03, -1.10136e-02, 6.19686e-03, -1.91101e-03, 8.02824e-05),
    (5.8877, 0.1777, None, 0.0, -3.52115e-02, 1.30631e-03, 9.11361e-03, -1.16121e-02, 4.57645e-03, -6.67663e-04),
    (3.2654, 0.25, L2, 0.0, -1.07425e-01, 8.95933e-03, 3.86217e-02, -3.53514e-02, 1.45996e-02, -2.19206e-03),
    (2.6036, 0.3892, None, 0.0, -9.87908e-02, 9.04076e-03, 2.88768e-02, -2.45315e-02, 9.53472e-03, -1.17908e-03),
    (5.2911, 0.6623, L3, 0.0, -2.2915e-02, -1.66584e-02, 4.00317e-03, -3.60859e-03, -5.60718e-04, 8.0474e-04),
    (-17.0715, 0.3967, None, 0.0, -1.68277e-02, -1.37744e-02, -3.15625e-03, 2.11154e-03, -3.04856e-04, 6.88405e-05),
    (-1.5442, 0.3877, L4, -1.00824, 7.47843e-02, -7.58035e-02, 2.70454e-02, 2.52522e-02, -2.43289e-02, 7.61017e-03, -8.41656e-04),
    (-2.2503, 0.055, None, 0.0, 4.36907e-03, 2.94338e-04, -9.08948e-03, 2.09049e-02, -1.13854e-02, 2.4941e-03, -1.84534e-04),
    (2.0172, 0.4508, L5, -3.06003, -6.2575e-02, 4.99842e-02, -5.56343e-02, 4.50721e-02, -2.39163e-02, 7.95143e-03, -1.60464e-03, 1.78472e-04, -8.3009e-06),
    (2.6426, 0.4346, None, 0.0, -2.50164e-02, -2.70916e-02, 1.65323e-02, -4.66243e-03, 3.97689e-04, 9.76742e-05, -2.85724e-05, 2.76114e-06, -9.69973e-08),
    (5.5114, 0.4506, L6, 0.0, 5.81143e-02, -6.40921e-02, 1.97058e-02, -3.87917e-03, 5.91158e-04, -5.6955e-05, 1.38356e-06, 2.34378e-07, -1.48578e-08),
    (-10.0, 0.2412, None, 0.0, 1.66942e-01, -1.20423e-01, 4.57261e-02, -1.08615e-02, 1.75514e-03, -2.06695e-04, 1.76079e-05, -9.50831e-07, 2.34729e-08),
    (6.2924, 0.4516, L7, 0.0, -7.73074e-02, 1.45995e-02, 8.53031e-04, 6.6694e-05, -3.13163e-04, 8.55994e-05, -1.01178e-05, 5.72883e-07, -1.27217e-08),
    (1.7017, 0.2272, None, -6.83221, -6.35514e-02, 2.245e-02, -6.0486e-03, 1.19326e-03, -1.83729e-04, 2.15098e-05, -1.66888e-06, 7.22346e-08, -1.29091e-09),
    (0.0, 0.21, (1.563, 51.3)),
    (0.0, 0.7766, None),
]  # fmt: skip


def build(rows):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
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


lens = build(ROWS)
out = {"f": focal_length(lens)}
for number in range(1, 8):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2]))
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
