"""US12000982B2/embodiment-2: miniature camera lens, 5 elements, 3.012 mm, f/2.25. RayOptics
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
EPD = 3.012 / 2.25
HALF_FIELD = 44.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.041, None),  # 1: stop
    (1.922, 0.735, (1.5444, 55.82)),
    (-7.334, 0.059, None),
    (-15.165, 0.211, (1.661, 20.53)),
    (3.844, 0.146, None),  # 5
    (8.328, 0.433, (1.5444, 55.82)),
    (17.38, 0.291, None),
    (-30.502, 0.626, (1.5346, 55.69)),
    (-0.987, 0.242, None),
    (6.99, 0.434, (1.5346, 55.69)),  # 10
    (0.79, 0.431, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.369, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.3252, -3.9187e-02, 4.3895e-01, -5.185e+00, 3.677e+01, -1.6931e+02, 4.9921e+02, -9.0935e+02, 9.3006e+02, -4.0851e+02),
    3: (95.125, -1.7339e-01, 5.081e-01, -1.7799e+00, -2.0115e+01, 1.8994e+02, -7.1535e+02, 1.4449e+03, -1.5473e+03, 6.934e+02),
    4: (350.31, -1.9948e-01, 8.5034e-01, -3.7844e+00, -7.0563e+00, 9.7667e+01, -3.2649e+02, 5.4871e+02, -4.7858e+02, 1.704e+02),
    5: (-0.11561, -2.1967e-01, 1.5317e+00, -6.2491e+00, 1.2619e+01, -7.7786e+00, -2.3879e+01, 6.4083e+01, -6.5109e+01, 2.5629e+01),
    6: (60.373, -4.1393e-01, 1.0063e+00, -3.3395e+00, 1.2858e+01, -4.7367e+01, 1.1654e+02, -1.7611e+02, 1.4594e+02, -4.9457e+01),
    7: (-199.0, -3.0567e-01, 3.3683e-01, -2.5086e+00, 1.2335e+01, -3.5259e+01, 6.0131e+01, -6.1072e+01, 3.3931e+01, -7.8245e+00),
    8: (200.0, -9.4063e-03, -3.6659e-01, 3.8214e-01, -3.1316e-01, 4.8267e-01, -5.196e-01, 1.4121e-01, 1.4466e-01, -7.8758e-02),
    9: (-2.1635, 1.6274e-01, -6.0518e-01, 9.1061e-01, -9.0481e-01, 4.897e-01, 6.6649e-02, -2.215e-01, 9.6714e-02, -1.3648e-02),
    10: (-12.959, -3.6685e-01, 7.2205e-02, 2.1653e-01, -2.3661e-01, 1.1713e-01, -3.0663e-02, 3.8132e-03, -9.4487e-05, -1.4492e-05),
    11: (-4.1768, -2.3183e-01, 2.0768e-01, -1.3099e-01, 5.7236e-02, -1.7156e-02, 3.4074e-03, -4.2428e-04, 2.9651e-05, -8.7352e-07),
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
