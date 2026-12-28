"""US11435556B2/table-1: miniature camera lens, 6 elements, 6.445 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 6.445 / 2.6
HALF_FIELD = 22.555

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.556, None),  # 1: stop
    (1.531, 0.577, (1.5264, 76.86)),
    (5.184, 0.055, None),
    (3.603, 0.556, (1.5444, 55.82)),
    (8.162, 0.123, None),  # 5
    (-13.33, 0.23, (1.661, 20.53)),
    (6.389, 0.264, None),
    (9.968, 0.23, (1.5444, 55.82)),
    (2.501, 0.77, None),
    (63.707, 0.335, (1.661, 20.53)),  # 10
    (-12.167, 1.219, None),
    (-3.076, 0.609, (1.5346, 55.69)),
    (-10.766, 0.392, None),
    (0.0, 0.2, (1.5168, 64.17)),
    (0.0, 0.125, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.50781, 2.1486e-04, 1.4677e-02, -1.3472e-02, 8.8067e-03, 1.8782e-03, -1.0885e-03, -9.961e-04),
    3: (2.4517, 1.4649e-02, 5.7226e-02, 2.2471e-02, -5.0488e-03, -1.3003e-02, -1.4693e-02, 8.1742e-03),
    4: (4.3207, 2.9515e-02, 8.0031e-02, 1.0147e-02, -8.2861e-03, -1.1337e-02, -1.1203e-02, 4.0379e-03),
    5: (24.234, -2.1144e-02, -2.2113e-02, 1.9843e-02, -8.6229e-03, -1.9406e-02, 2.277e-02, -8.2509e-03),
    6: (-482.14, -1.1763e-02, 1.0151e-01, -6.723e-02, 2.0588e-02, 9.8419e-02, -1.397e-01, 6.5557e-02),
    7: (-460.0, 1.8008e-01, -1.4266e-01, 2.5494e-01, 4.7342e-01, -8.8335e-01, 3.5832e-01, 2.6149e-01),
    8: (89.551, -3.2692e-01, 1.1015e-01, 4.1641e-01, -7.7895e-01, -1.1348e-01, 1.2963e+00, -1.1012e+00),
    9: (-17.579, -1.0864e-01, 1.5219e-01, -2.6652e-02, -6.2423e-02, -1.3714e-02, 1.0825e-04, 2.2444e-02),
    10: (89.625, -5.5395e-02, -4.4782e-03, 2.3626e-02, -4.6383e-03, -1.877e-03, 8.7557e-04, -1.8434e-04),
    11: (-16.297, -5.21e-02, 5.3599e-03, 3.3305e-03, 2.1914e-03, 9.192e-05, -3.4607e-04, 3.0756e-06),
    12: (-0.16082, -6.9184e-02, 2.7189e-02, -4.0178e-03, -2.7485e-04, 3.4958e-04, -5.9541e-05, 2.6755e-06),
    13: (-8.5036, -1.1705e-01, 4.294e-02, -1.0459e-02, 9.8146e-04, 2.2398e-04, -8.2659e-05, 7.8517e-06),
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
