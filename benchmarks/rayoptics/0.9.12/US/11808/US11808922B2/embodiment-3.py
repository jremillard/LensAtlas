"""US11808922B2/embodiment-3: wide-angle lens, 6 elements, 2.259 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.259 / 2.2
HALF_FIELD = 58.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.836, None),  # 1: stop
    (78.432, 0.279, (1.5444, 55.82)),
    (1.808, 0.48, None),
    (2.505, 0.868, (1.5444, 55.82)),
    (-2.139, 0.171, None),  # 5
    (-10471.576, 0.21, (1.661, 20.53)),
    (5.239, 0.104, None),
    (2.921, 0.477, (1.5444, 55.82)),
    (2.874, 0.28, None),
    (4.594, 0.615, (1.5444, 55.82)),  # 10
    (-1.183, 0.112, None),
    (1.538, 0.402, (1.661, 20.53)),
    (0.689, 0.636, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.456, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (181.98, 4.0719e-01, -5.1865e-01, 6.0181e-01, -5.2709e-01, 2.7175e-01, -7.4236e-02, 8.7993e-03),
    3: (-0.42936, 6.5614e-01, -3.0491e-01, -7.0741e-02, 2.3917e+00, -3.7155e+00, 6.6838e-01, 1.1076e+00),
    4: (-16.303, 1.5329e-01, -7.672e-02, -9.8661e-01, 5.3932e+00, -1.8411e+01, 3.253e+01, -2.5225e+01),
    5: (-2.0692, -1.8104e-01, -5.9907e-01, 2.2132e+00, -4.99e+00, 6.0944e+00, -3.6849e+00, 5.8984e-01),
    6: (-200.0, 1.014e-02, -1.1479e+00, 1.9142e+00, -1.2147e+00, -1.0447e+00, 1.8431e+00, -6.2761e-01),
    7: (-200.0, 1.8223e-01, -6.9481e-01, 7.837e-01, -6.7007e-02, -7.2315e-01, 6.4939e-01, -1.6504e-01),
    8: (-15.454, -3.3288e-01, 9.0483e-01, -1.5398e+00, 1.7332e+00, -1.2137e+00, 4.7893e-01, -8.2451e-02),
    9: (-58.62, -1.4117e-01, -3.988e-01, 1.0185e+00, -1.2655e+00, 9.2594e-01, -3.5191e-01, 5.2404e-02),
    10: (3.2032, 2.5018e-01, -4.2154e-01, 4.0239e-01, -2.8572e-01, 1.168e-01, -2.385e-02, 1.9053e-03),
    11: (-7.3428, 2.7669e-01, 1.1845e-02, -2.2346e-01, 1.6585e-01, -5.8907e-02, 1.0548e-02, -7.538e-04),
    12: (-4.573, -1.4157e-01, 1.7768e-02, -4.5427e-02, 5.6833e-02, -3.0897e-02, 7.8086e-03, -7.4372e-04),
    13: (-4.1269, -9.7153e-02, 1.5073e-02, 6.9643e-03, -5.2965e-03, 1.4057e-03, -1.7457e-04, 8.5305e-06),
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
