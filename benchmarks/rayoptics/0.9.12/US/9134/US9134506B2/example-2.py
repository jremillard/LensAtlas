"""US9134506B2/example-2: miniature camera lens, 5 elements, 3.58 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 3.58 / 2.8
HALF_FIELD = 39.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.281, 0.488, (1.544, 55.6)),
    (-6.672, 0.073, None),
    (-2.99, 0.291, (1.638, 23.3)),
    (17.871, 0.271, None),  # 5
    (5.699, 0.386, (1.535, 56.1)),
    (5.049, 0.364, None),
    (-3.483, 0.306, (1.544, 55.6)),
    (-1.112, 0.412, None),
    (-2.455, 0.291, (1.525, 56)),  # 10
    (1.089, 0.2, None),
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.46, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.231, 2.812e-03, -8.227e-02, -2.075e-01, -4.139e-01, 0.0, 0.0, 0.0),
    3: (0.0, -1.227e-01, -2.524e-02, 1.581e-01, -1.396e+00, 9.63e-01, 0.0, 0.0),
    4: (0.0, 2.771e-01, 2.763e-01, -3.512e-01, -8.447e-01, 1.392e+00, 0.0, 0.0),
    5: (0.0, 3.381e-01, 3.197e-01, -4.528e-01, 3.312e-01, 2.13e+00, -3.966e+00, 0.0),
    6: (0.0, -3.148e-01, 1.61e-01, 7.19e-02, -3.015e-01, 6.246e-01, 2.838e-01, -1.016e+00),
    7: (-68.29, -2.355e-01, -1.315e-01, 1.128e-01, -6e-02, 6.665e-02, 6.632e-02, -6.472e-02),
    8: (6.331, 5.988e-02, -1.231e-01, -8.573e-02, 2.828e-02, -3.535e-02, 2.409e-02, 0.0),
    9: (-5.107, 2.077e-03, 1.526e-01, -1.807e-01, 8.401e-02, -1.256e-02, -7.228e-04, 0.0),
    10: (0.0, -1.99e-01, 8.047e-02, 1.38e-03, 1.831e-04, -4.237e-04, -1.611e-04, 0.0),
    11: (-10.19, -1.77e-01, 8.804e-02, -3.015e-02, 4.743e-03, -2.921e-04, 4.119e-05, -1.27e-05),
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
