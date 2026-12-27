"""US9291798B2/example-4: miniature camera lens, 6 elements, 6.769 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.769 / 2.4
HALF_FIELD = 41.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.185, None),  # 1: stop
    (4.143, 1.151, (1.5438, 55.57)),
    (-9.595, 0.093, None),
    (18.832, 0.5, (1.6142, 25.58)),
    (3.909, 0.615, None),  # 5
    (9.711, 0.743, (1.5346, 56.16)),
    (40.003, 0.556, None),
    (-4.0, 1.203, (1.5346, 56.16)),
    (-2.087, 0.053, None),
    (9.339, 0.79, (1.6142, 25.58)),  # 10
    (4.868, 0.741, None),
    (6.116, 1.045, (1.5346, 56.16)),
    (2.542, 0.7, None),
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.747, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.21e-03, -1.344e-03, 2.102e-04, -1.834e-04, 0.0, 0.0, 0.0),
    3: (0.0, 9.089e-03, -6.188e-03, -8.021e-04, 3.026e-04, 0.0, 0.0, 0.0),
    4: (0.0, 1.356e-03, 8.687e-05, -2.835e-03, 6.743e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.38e-02, 6.421e-03, -2.27e-03, 3.122e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.697e-02, 1.118e-03, -4.534e-04, 1.247e-04, 0.0, 0.0, 0.0),
    7: (0.0, -9.231e-03, -4.131e-04, -1.512e-04, 6.095e-05, 0.0, 0.0, 0.0),
    8: (0.0, 2.258e-03, 2.354e-03, -2.729e-05, -1.322e-05, 0.0, 0.0, 0.0),
    9: (-2.83, -1.203e-02, 2.072e-03, 1.06e-04, -1.255e-05, -5.059e-07, 2.375e-08, 0.0),
    10: (0.0, -4.884e-04, -6.555e-04, 2.96e-05, -3.614e-06, 1.698e-07, 0.0, 0.0),
    11: (0.0, -6.509e-03, -1.346e-04, 5.936e-06, -1.811e-07, 1.739e-08, -6.431e-10, 0.0),
    12: (0.0, -1.584e-02, 5.714e-04, 7.833e-06, -9.034e-07, 1.272e-08, 2.255e-10, -5.148e-12),
    13: (-4.906, -8.46e-03, 4.204e-04, -1.818e-05, 4.686e-07, -8.04e-09, 1.149e-10, 0.0),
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
