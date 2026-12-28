"""US9291798B2/example-3: miniature camera lens, 6 elements, 6.765 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.765 / 2.4
HALF_FIELD = 41.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.185, None),  # 1: stop
    (4.045, 1.107, (1.5438, 55.57)),
    (-9.409, 0.092, None),
    (27.849, 0.5, (1.6142, 25.58)),
    (4.146, 0.664, None),  # 5
    (9.263, 0.71, (1.5346, 56.16)),
    (37.916, 0.583, None),
    (-4.0, 1.32, (1.5346, 56.16)),
    (-2.016, 0.053, None),
    (12.018, 0.79, (1.6142, 25.58)),  # 10
    (5.129, 0.626, None),
    (5.903, 1.045, (1.5346, 56.16)),
    (2.44, 0.7, None),
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.778, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.321e-03, -1.169e-03, 1.335e-04, -1.753e-04, 0.0, 0.0, 0.0),
    3: (0.0, 1.017e-02, -5.693e-03, -9.045e-04, 2.848e-04, 0.0, 0.0, 0.0),
    4: (0.0, 2.905e-03, 7.463e-04, -2.813e-03, 6.371e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.319e-02, 6.718e-03, -2.27e-03, 3.063e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.643e-02, 7.583e-04, -4.596e-04, 1.284e-04, 0.0, 0.0, 0.0),
    7: (0.0, -8.716e-03, -4.328e-04, -1.578e-04, 6.544e-05, 0.0, 0.0, 0.0),
    8: (0.0, -7.353e-05, 2.341e-03, -2.067e-05, -1.261e-05, 0.0, 0.0, 0.0),
    9: (-2.719, -1.185e-02, 1.71e-03, 9.533e-05, -1.102e-05, -3.537e-07, 1.675e-08, 0.0),
    10: (0.0, 1.516e-04, -6.113e-04, 2.562e-05, -3.599e-06, 1.878e-07, 0.0, 0.0),
    11: (0.0, -5.996e-03, -1.191e-04, 4.17e-06, -9.897e-08, 1.972e-08, -7.065e-10, 0.0),
    12: (0.0, -1.536e-02, 5.61e-04, 7.604e-06, -9.052e-07, 1.218e-08, 2.204e-10, -4.665e-12),
    13: (-4.942, -8.186e-03, 4.145e-04, -1.769e-05, 4.691e-07, -8.036e-09, 9.571e-11, 0.0),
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
