"""US11314057B2/embodiment-3: miniature camera lens, 6 elements, 3.349 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.349 / 1.9
HALF_FIELD = 38.645

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.251, None),  # 1: stop
    (1.369, 0.687, (1.5457, 55.95)),
    (3.186, 0.048, None),
    (3.268, 0.143, (1.6664, 20.4)),
    (2.699, 0.276, None),  # 5
    (17.361, 0.244, (1.5457, 55.95)),
    (9.829, 0.094, None),
    (24.765, 0.307, (1.6664, 20.4)),
    (7.868, 0.131, None),
    (-6.443, 0.58, (1.5457, 55.95)),  # 10
    (-1.187, 0.794, None),
    (-9.019, 0.159, (1.5137, 56.26)),
    (1.492, 0.349, None),
    (0.0, 0.21, (1.5183, 64.17)),
    (0.0, 0.162, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.064152, -3.6527e-03, 4.0893e-02, -1.6181e-01, 3.152e-01, -3.6457e-01, 2.3763e-01, -8.5082e-02),
    3: (-20.846, -2.1324e-01, 3.7849e-01, -4.6162e-01, 4.5415e-01, -2.8479e-01, -1.8653e-01, 1.8715e-01),
    4: (-5.0269, -3.241e-01, 7.0396e-01, -4.3644e-01, -3.5153e-02, 1.1714e-01, -4.3615e-02, -3.0459e-02),
    5: (1.4421, -1.1924e-01, 5.976e-01, -8.133e-01, 1.5405e+00, -2.2109e+00, 1.6867e+00, -2.4512e-01),
    6: (437.99, -1.2694e-01, -6.5602e-02, 2.4685e-01, -1.08e+00, 1.5409e+00, -9.6252e-01, 3.1922e-03),
    7: (109.04, -2.3885e-01, -2.3276e-01, 1.2696e+00, -2.7727e+00, 2.5554e+00, -1.1204e+00, 1.7255e-01),
    8: (85.306, -4.3992e-01, 1.386e-01, 1.4349e-01, 4.6622e-01, -2.082e+00, 2.0627e+00, -6.0612e-01),
    9: (22.133, -2.844e-01, 1.4645e-02, 3.162e-01, -4.0556e-01, 1.8712e-01, -2.1583e-02, -1.0933e-03),
    10: (28.811, -3.3081e-02, -8.5151e-02, -5.0031e-02, 3.1809e-01, -3.8396e-01, 1.5967e-01, -7.7442e-03),
    11: (-1.8696, -2.3714e-02, -7.2679e-03, -1.0035e-01, 1.4472e-01, -9.3772e-02, 1.9815e-02, 1.8653e-03),
    12: (-19.009, -2.6982e-01, 1.102e-01, 2.5548e-03, -1.5804e-02, 4.2978e-03, -4.7151e-04, 3.1937e-05),
    13: (-5.7542, -1.8485e-01, 1.0574e-01, -4.4686e-02, 1.3511e-02, -2.639e-03, 2.6976e-04, -1.0253e-05),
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
