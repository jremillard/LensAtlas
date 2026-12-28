"""US11644648B2/embodiment-1: wide-angle lens, 6 elements, 3.097 mm, f/2.15. RayOptics 0.9.12.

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
EPD = 3.097 / 2.15
HALF_FIELD = 45.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.018, None),  # 1: stop
    (3.712, 0.379, (1.5445, 55.99)),
    (10.222, 0.125, None),
    (-9.983, 0.365, (1.5445, 55.99)),
    (-2.241, 0.106, None),  # 5
    (4.12, 0.234, (1.6613, 20.37)),
    (2.493, 0.391, None),
    (-4.924, 0.5, (1.5352, 56.09)),
    (-1.868, 0.273, None),
    (-0.818, 0.331, (1.6713, 19.24)),  # 10
    (-1.095, 0.03, None),
    (1.129, 0.842, (1.5352, 56.09)),
    (0.979, 1.034, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (23.896, -7.8084e-02, 2.9369e-01, -8.5994e+00, 6.2157e+01, -2.098e+02, 3.3661e+02, -2.0998e+02),
    3: (-54.755, -3.6293e-02, 1.1424e+00, -6.1912e+00, 1.5631e+01, -1.4266e+01, -9.9529e+00, 1.4958e+01),
    4: (19.394, 3.4788e-02, 5.4549e-01, -2.5924e+00, 5.795e+00, -6.6739e+00, 1.6784e+00, -3.0961e+00),
    5: (1.8049, -7.3338e-02, 3.5185e-01, -9.7817e-01, 9.6243e-01, 1.4335e+00, -4.8549e+00, 3.1704e+00),
    6: (-210.65, -1.4275e-01, -1.6943e-01, -3.4251e-02, 4.4426e-01, -2.6207e-01, -4.1691e-01, 5.2533e-01),
    7: (-34.956, -1.0439e-01, -1.1394e-01, 2.592e-03, 5.7502e-02, -2.3726e-02, -3.1138e-02, 4.5229e-02),
    8: (-10.482, -8.3304e-02, 3.3971e-02, -5.4954e-03, -3.1472e-02, 8.0089e-03, 6.807e-02, -3.8106e-02),
    9: (1.0801, -8.7923e-02, 5.2444e-02, 1.5304e-02, 6.3958e-03, 1.0852e-02, 3.3831e-03, -3.9605e-03),
    10: (-4.4452, -8.6893e-03, -7.6238e-03, 9.8026e-03, -2.2086e-03, -5.2121e-03, -2.0275e-03, 7.0424e-04),
    11: (-3.2451, 5.2829e-02, -1.3273e-02, -2.6217e-03, -5.6374e-04, -7.619e-05, 4.477e-05, 7.1174e-05),
    12: (-5.4246, -6.2758e-02, 5.1585e-03, 2.816e-04, 2.5328e-05, -5.9146e-07, -2.2363e-06, -3.5578e-07),
    13: (-3.7665, -3.9305e-02, 6.8926e-03, -8.1571e-04, 3.3333e-05, 1.3225e-06, 5.3292e-08, -2.4027e-08),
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
