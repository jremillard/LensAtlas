"""US11892600B2/embodiment-2: miniature camera lens, 5 elements, 3.403 mm, f/2.45. RayOptics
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
EPD = 3.403 / 2.45
HALF_FIELD = 43.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.139, None),  # 1: stop
    (1.533, 0.538, (1.5444, 55.82)),
    (42.989, 0.043, None),
    (25.303, 0.214, (1.661, 20.53)),
    (3.196, 0.237, None),  # 5
    (4.144, 0.288, (1.5444, 55.82)),
    (4.388, 0.343, None),
    (-4.295, 0.645, (1.5444, 55.82)),
    (-1.228, 0.548, None),
    (5.12, 0.355, (1.5346, 55.69)),  # 10
    (1.086, 0.513, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.50567, -4.5614e-02, 2.5056e-02, 8.7818e-02, -6.4112e+00, 5.1141e+01, -1.9428e+02, 3.9111e+02, -4.0232e+02, 1.6611e+02),
    3: (-180.0, -2.3501e-01, 1.3769e+00, -1.0802e+01, 7.5276e+01, -3.4297e+02, 9.3225e+02, -1.4788e+03, 1.27e+03, -4.5784e+02),
    4: (108.75, -1.669e-01, 1.0062e+00, -8.0613e-01, -7.7175e+00, 4.5075e+01, -1.5588e+02, 3.2907e+02, -3.6773e+02, 1.6507e+02),
    5: (5.8771, -8.3895e-02, 3.3385e-01, 2.2844e+00, -1.8126e+01, 6.8656e+01, -1.6739e+02, 2.6041e+02, -2.2953e+02, 8.5962e+01),
    6: (-76.023, -1.8506e-01, -6.0915e-01, 5.2136e+00, -2.5561e+01, 7.874e+01, -1.5247e+02, 1.7797e+02, -1.1326e+02, 3.0319e+01),
    7: (4.4741, -2.2797e-01, 8.4484e-02, -8.8349e-01, 4.2661e+00, -1.1526e+01, 1.8449e+01, -1.7589e+01, 9.253e+00, -2.0309e+00),
    8: (7.5782, -1.797e-02, 1.6955e-01, -1.0567e+00, 2.7071e+00, -3.9513e+00, 3.4887e+00, -1.8453e+00, 5.3309e-01, -6.2796e-02),
    9: (-1.431, -2.2751e-02, 1.1987e-01, -3.1271e-01, 4.2012e-01, -2.8568e-01, 1.1858e-01, -3.6464e-02, 8.1977e-03, -9.0338e-04),
    10: (-158.49, -3.0561e-01, 1.8874e-01, -4.7027e-02, -5.221e-03, 7.212e-03, -2.1828e-03, 3.3009e-04, -2.5569e-05, 8.0839e-07),
    11: (-5.7213, -1.6957e-01, 1.0417e-01, -4.0888e-02, 9.1466e-03, -7.0907e-04, -1.7892e-04, 5.454e-05, -5.6786e-06, 2.1624e-07),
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
