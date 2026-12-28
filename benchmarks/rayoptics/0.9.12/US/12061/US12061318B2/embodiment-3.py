"""US12061318B2/embodiment-3: miniature camera lens, 6 elements, 7.333 mm, f/1.89. RayOptics
0.9.12.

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
EPD = 7.333 / 1.89
HALF_FIELD = 23.14

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.889, None),  # 1: stop
    (2.262, 1.1, (1.5444, 55.82)),
    (28.599, 0.037, None),
    (3.224, 0.296, (1.661, 20.53)),
    (1.813, 0.73, None),  # 5
    (3.431, 0.58, (1.5444, 55.82)),
    (6.88, 0.505, None),
    (6.013, 0.25, (1.661, 20.53)),
    (4.874, 0.744, None),
    (-6.759, 0.764, (1.5444, 55.82)),  # 10
    (4.225, 0.132, None),
    (7.232, 0.715, (1.661, 20.53)),
    (-51.033, 0.613, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.581, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1937, 1.1938e-03, -5.9732e-04, 6.7461e-04, -7.8861e-04, 5.0963e-04, -2.0808e-04, 4.9451e-05, -6.2921e-06, 2.7701e-07),
    3: (-200.0, 1.887e-02, -9.959e-03, 6.142e-03, -3.917e-03, 2.1125e-03, -8.2338e-04, 2.014e-04, -2.7489e-05, 1.5834e-06),
    4: (-3.0926, -2.2137e-02, 1.6382e-02, -3.969e-03, -2.0804e-03, 3.4965e-03, -2.0846e-03, 6.5651e-04, -1.0805e-04, 7.4242e-06),
    5: (-0.39136, -5.2327e-02, 3.4655e-02, -1.4776e-02, 5.5945e-03, 4.3657e-04, -1.9293e-03, 1.1595e-03, -3.3326e-04, 3.8552e-05),
    6: (3.4694, -5.6211e-03, 4.6064e-03, -4.5547e-03, 1.1716e-02, -1.571e-02, 1.2413e-02, -5.4905e-03, 1.2297e-03, -1.0036e-04),
    7: (11.225, -2.0101e-02, 1.2485e-02, -2.1582e-02, 4.0426e-02, -5.1161e-02, 4.239e-02, -2.1723e-02, 6.222e-03, -7.5667e-04),
    8: (-81.088, -5.4412e-02, -4.0036e-02, 2.4614e-02, 3.8386e-03, -3.3421e-02, 3.5849e-02, -1.815e-02, 4.0178e-03, -1.8985e-04),
    9: (-88.215, 6.3133e-04, -1.3769e-01, 2.1717e-01, -2.6939e-01, 2.4537e-01, -1.549e-01, 6.3846e-02, -1.5465e-02, 1.6883e-03),
    10: (-63.043, -9.344e-02, 2.9135e-02, -3.6276e-02, 2.0279e-02, 3.6955e-04, -1.2241e-02, 9.8572e-03, -3.4276e-03, 4.6269e-04),
    11: (-26.984, -6.2882e-02, 4.2497e-02, -3.7472e-02, 2.5749e-02, -1.3001e-02, 4.4344e-03, -9.3284e-04, 1.0764e-04, -5.176e-06),
    12: (8.5534, -9.2716e-02, 4.4443e-02, -2.6639e-02, 1.5641e-02, -7.7186e-03, 2.6889e-03, -5.8057e-04, 6.8287e-05, -3.3208e-06),
    13: (-349.48, -4.2958e-02, 6.2135e-03, 9.637e-04, -1.4842e-03, 7.0503e-04, -1.8686e-04, 2.8905e-05, -2.4843e-06, 9.3737e-08),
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
