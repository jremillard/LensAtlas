"""US12032130B2/embodiment-2: wide-angle lens, 6 elements, 3.251 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.251 / 2.4
HALF_FIELD = 61.19

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.875, None),  # 1: stop
    (-5.647, 0.359, (1.5346, 55.69)),
    (-30.655, 1.021, None),
    (2.849, 0.334, (1.5444, 55.82)),
    (7.182, 0.275, None),  # 5
    (-61.41, 0.762, (1.5444, 55.82)),
    (-1.396, 0.02, None),
    (17.841, 0.255, (1.64, 23.54)),
    (2.233, 0.539, None),
    (-4.025, 1.552, (1.5444, 55.82)),  # 10
    (-1.016, 0.284, None),
    (7.607, 0.569, (1.5876, 29.04)),
    (1.026, 0.607, None),
    (0.0, 0.21, (1.5168, 64.21)),
    (0.0, 0.577, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-21.172, 1.1153e-01, -5.8722e-02, 3.3985e-02, -1.5362e-02, 4.9564e-03, -1.0515e-03, 1.3375e-04, -8.9013e-06, 2.1951e-07),
    3: (-66.257, 1.5084e-01, -6.6538e-02, 3.8264e-02, -1.7291e-03, -1.8239e-02, 1.657e-02, -6.8856e-03, 1.3931e-03, -1.1173e-04),
    4: (-0.62105, 1.6964e-02, -1.4262e-01, 6.2848e-01, -1.9729e+00, 3.6739e+00, -4.2265e+00, 2.9015e+00, -1.0748e+00, 1.6418e-01),
    5: (-42.836, 1.1588e-02, -1.1397e-01, 5.6465e-01, -2.4623e+00, 6.2754e+00, -9.7374e+00, 9.0147e+00, -4.5142e+00, 9.3359e-01),
    6: (-80.0, -3.3293e-02, -6.3635e-02, -7.2675e-02, 5.5863e-01, -2.299e+00, 4.8036e+00, -5.5953e+00, 3.1229e+00, -5.3718e-01),
    7: (-2.2683, 5.8998e-02, -5.2771e-01, 1.5435e+00, -4.2246e+00, 8.3826e+00, -1.1094e+01, 9.1637e+00, -4.2754e+00, 8.5621e-01),
    8: (-29.671, -1.5909e-01, 1.593e-01, -5.1604e-01, 1.0695e+00, -1.531e+00, 1.4927e+00, -9.247e-01, 3.2302e-01, -4.8161e-02),
    9: (-26.713, -1.1811e-02, -2.0167e-02, 1.0959e-02, -6.0687e-04, 8.5886e-04, -1.9329e-03, 1.0657e-03, -2.4596e-04, 2.0892e-05),
    10: (-3.9624, -4.0134e-02, 3.7083e-02, -5.1562e-02, 7.2059e-02, -5.7455e-02, 2.5647e-02, -6.423e-03, 8.4575e-04, -4.5667e-05),
    11: (-1.455, 1.1119e-01, -1.6305e-01, 1.4104e-01, -8.7063e-02, 3.7061e-02, -1.0305e-02, 1.7805e-03, -1.7395e-04, 7.3604e-06),
    12: (-6.2389, -5.8613e-02, 8.9785e-03, 9.6903e-04, -7.2204e-04, 1.5837e-04, -1.913e-05, 1.3458e-06, -5.1681e-08, 8.3924e-10),
    13: (-4.457, -3.6611e-02, 9.9315e-03, -1.9938e-03, 2.803e-04, -2.679e-05, 1.6486e-06, -6.1261e-08, 1.2407e-09, -1.0474e-11),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
