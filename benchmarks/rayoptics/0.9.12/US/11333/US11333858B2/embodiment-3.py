"""US11333858B2/embodiment-3: miniature camera lens, 6 elements, 3.456 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 3.456 / 2.8
HALF_FIELD = 42.705

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.56, 0.407, (1.5439, 55.95)),
    (1.951, 0.05, None),
    (1.72, 0.372, (1.5439, 55.95)),
    (5.644, 0.264, None),  # 5
    (-6.122, 0.467, (1.5672, 37.49)),
    (-1.04, 0.067, None),
    (-0.96, 0.282, (1.6713, 19.24)),
    (-96.084, 0.147, None),
    (5.106, 0.566, (1.6713, 19.24)),  # 10
    (-2.475, 0.284, None),
    (13.9, 0.639, (1.5843, 28.25)),
    (1.325, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.341, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.1841, -1.4507e-01, -9.5693e-02, -4.5002e-01, 3.6559e-01, -4.5931e-01, 6.2053e-01, -3.1545e+00, 0.0, 0.0),
    3: (0.0, -2.4096e-01, 1.0243e-02, -1.1379e+00, 1.931e+00, 7.9441e-02, 1.2085e+00, 7.3228e-04, 0.0, 0.0),
    4: (0.0, -1.9165e-01, 1.762e-01, -1.8646e+00, 2.6344e+00, 1.4871e+00, -5.5704e-01, 1.6763e-03, 0.0, 0.0),
    5: (0.0, -2.0272e-02, -1.6323e-01, 2.5132e-02, -4.1513e-01, -7.0776e-01, 2.8682e-01, 3.8316e+00, 0.0, 0.0),
    6: (12.817, -1.2178e-01, -1.0931e-01, -4.9014e-01, 8.3563e-01, -7.7552e-01, -1.6151e+00, -1.0731e+00, 0.0, 0.0),
    7: (-9.4277, -2.2053e-01, -2.5724e-01, 7.5675e-02, 2.4013e-01, -9.0053e-02, -2.1397e-01, -1.7148e-01, 0.0, 0.0),
    8: (-9.0881, -3.5348e-01, 1.8478e-01, -8.7008e-01, 1.7407e+00, -2.4549e+00, 2.315e+00, -7.7766e-01, 0.0, 0.0),
    9: (0.0, -1.8196e-01, -4.1067e-02, 1.1646e-01, -3.2607e-01, 3.6126e-01, -2.0212e-01, 6.8937e-02, 0.0, 0.0),
    10: (0.0, -4.0432e-02, -2.8959e-02, -2.656e-01, 4.6856e-01, -4.298e-01, 1.7678e-01, -2.1807e-02, 0.0, 0.0),
    11: (-7.6514, 2.3224e-01, -4.2801e-01, 3.6661e-01, -1.8661e-01, 5.8943e-02, -1.0564e-02, 8.0481e-04, 0.0, 0.0),
    12: (28.146, -7.2879e-02, -3.422e-01, 3.9e-01, -1.8432e-01, 4.4086e-02, -4.154e-03, -3.6912e-04, 1.1912e-04, -7.8595e-06),
    13: (-2.8301, -2.1636e-01, 1.2609e-01, -5.7407e-02, 2.1048e-02, -5.9379e-03, 1.1624e-03, -1.433e-04, 9.8091e-06, -2.7853e-07),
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
