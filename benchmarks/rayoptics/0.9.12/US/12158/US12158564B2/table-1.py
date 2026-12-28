"""US12158564B2/table-1: wide-angle lens, 5 elements, 2.488 mm, f/2.29. RayOptics 0.9.12.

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
EPD = 2.488 / 2.29
HALF_FIELD = 52.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.006, None),  # 1: stop
    (2.976, 0.358, (1.5444, 55.95)),
    (-13.821, 0.244, None),
    (10.416, 0.407, (1.5444, 55.95)),
    (-12.215, 0.227, None),  # 5
    (-1.464, 0.23, (1.67, 19.24)),
    (-3.155, 0.03, None),
    (-6.189, 0.62, (1.5444, 55.95)),
    (-1.278, 0.032, None),
    (1.114, 0.66, (1.5346, 56.12)),  # 10
    (0.708, 0.672, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-69.126, 3.4333e-01, -5.5663e+00, 6.8877e+01, -6.1759e+02, 3.603e+03, -1.3498e+04, 3.1262e+04, -4.0714e+04, 2.279e+04),
    3: (261.58, -2.7187e-01, -3.0595e-01, -1.2533e+00, 3.185e+01, -2.53e+02, 1.0286e+03, -2.3076e+03, 2.7182e+03, -1.3056e+03),
    4: (143.98, -5.8892e-01, 3.9316e+00, -3.202e+01, 1.5593e+02, -4.929e+02, 1.0067e+03, -1.27e+03, 8.9986e+02, -2.7394e+02),
    5: (-169.82, -6.7899e-01, 1.8555e+00, -4.2456e+00, 4.2219e-01, 1.5666e+01, -2.6263e+01, 1.0568e+01, 8.0945e+00, -5.6499e+00),
    6: (1.1716, -2.1767e+00, 8.8733e+00, -1.5859e+01, -5.2407e+00, 9.5049e+01, -2.1466e+02, 2.3495e+02, -1.2961e+02, 2.8802e+01),
    7: (-34.142, -1.3696e+00, 5.7869e+00, -1.8747e+01, 4.1184e+01, -5.7975e+01, 5.1469e+01, -2.7855e+01, 8.4091e+00, -1.0886e+00),
    8: (-57.956, 1.1474e+00, -3.2573e+00, 5.5971e+00, -6.4794e+00, 5.1539e+00, -2.7807e+00, 9.69e-01, -1.9578e-01, 1.7321e-02),
    9: (-2.7374, 3.7229e-01, 6.4047e-02, -1.2894e+00, 2.121e+00, -1.7656e+00, 8.6743e-01, -2.5449e-01, 4.1271e-02, -2.8473e-03),
    10: (-3.8775, -1.9129e-01, 8.787e-02, -2.1559e-01, 2.3533e-01, -1.2376e-01, 3.7345e-02, -6.8183e-03, 7.1825e-04, -3.4033e-05),
    11: (-3.7553, -4.7008e-02, -4.6129e-02, 5.9133e-02, -3.4118e-02, 1.1781e-02, -2.5395e-03, 3.3425e-04, -2.4579e-05, 7.7412e-07),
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
