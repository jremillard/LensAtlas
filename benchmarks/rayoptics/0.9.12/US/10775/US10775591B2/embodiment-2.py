"""US10775591B2/embodiment-2: miniature camera lens, 6 elements, 4.164 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 4.164 / 2.1
HALF_FIELD = 40.145

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.193, None),  # 1: stop
    (2.387, 0.235, (1.4934, 38)),
    (3.166, 0.049, None),
    (2.994, 0.537, (1.54, 55.9)),
    (14.706, 0.069, None),  # 5
    (6.459, 0.206, (1.6063, 23.5)),
    (3.566, 0.44, None),
    (10.034, 0.319, (1.9128, 55.8)),
    (-10.682, 0.552, None),
    (-2.542, 0.307, (1.7094, 21.4)),  # 10
    (-3.858, 0.644, None),
    (1.834, 0.899, (1.5513, 55.7)),
    (1.283437, 0.526, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.319, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.4601, 3.77324e-04, -3.576735e-03, -5.763145e-03, 7.387177e-03, -8.863443e-03, 2.608203e-03, -3.980022e-03),
    3: (6.661, -2.145562e-03, -3.2310118e-02, 3.7991152e-02, 1.0452577e-02, -1.1452943e-02, -2.137281e-03, -1.3621803e-02),
    4: (2.8511, 6.920952e-03, -3.0249633e-02, 1.5745197e-02, 4.0384591e-02, -2.6826581e-02, -2.896118e-03, 6.36085e-04),
    5: (-106.38, -4.7471857e-02, 2.1982052e-02, -1.2763077e-01, 7.2918845e-02, 2.3278958e-02, -9.287534e-03, -2.974316e-03),
    6: (-20.239, -1.3033508e-01, 6.178068e-03, -3.4151209e-02, -2.3231866e-02, 8.7706471e-02, -3.1854931e-02, 6.18918e-04),
    7: (-15.325, -5.7165195e-02, 3.4775403e-02, -1.4559231e-01, 1.8724488e-01, -1.1915421e-01, 3.5433862e-02, -2.436936e-03),
    8: (49.608, 2.5635077e-02, -3.3094188e-02, 6.2165995e-02, -5.930532e-02, -3.870341e-03, 2.5497059e-02, -1.0403734e-02),
    9: (-256.12, 4.5159009e-02, -5.9943143e-02, 1.2057522e-01, -1.0620309e-01, 3.7923276e-02, -6.927782e-03, 8.98942e-04),
    10: (-1.13, 1.9415299e-01, -2.8732929e-01, 3.8876932e-01, -4.3525016e-01, 3.0662426e-01, -1.1618161e-01, 1.7446663e-02),
    11: (-94.572, -8.4971626e-02, 2.0851037e-01, -2.6037119e-01, 1.7407049e-01, -6.5404837e-02, 1.27e-02, -9.84e-04),
    12: (-1.4585, -8.4971626e-02, 2.9356215e-02, -3.433336e-03, 3.96786e-06, 3.87e-05, 1.11e-06, -5.52e-07),
    13: (-2.741, -1.3258599e-01, 1.6256194e-02, -2.686997e-03, 1.81068e-04, 2.81e-06, -6.21e-07, 4.97e-09),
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
