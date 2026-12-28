"""US10976522B2/table-6: wide-angle lens, 6 elements, 9.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 9.5 / 2.8
HALF_FIELD = 47.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.254, 6.554, (1.55332, 71.7)),  # 1
    (4.576, 1.62, None),
    (30.772, 1.995, (1.82115, 24.1)),
    (13.328, 4.929, None),
    (0.0, 0.218, None),  # 5: stop
    (5.578, 1.862, (1.55332, 71.7)),
    (-12.347, 0.1, None),
    (24.394, 1.578, (1.55032, 75.5)),
    (-24.394, 0.7, (1.80518, 25.5)),
    (9.091, 0.1, None),  # 10
    (6.143, 2.843, (1.55332, 71.7)),
    (-7.065, 2.055, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, 1.19311e-04, -9.26126e-05, 0.0, 1.133e-06, 0.0, -1.26591e-06, 0.0, 5.48933e-08, 0.0, -1.11127e-09, 0.0, 8.96002e-12, 0.0, 1.40249e-14, 0.0, -4.01686e-16),
    2: (-1.0, 3.66659e-04, -2.562e-04, 0.0, -1.40492e-04, 0.0, -1.46788e-06, 0.0, 3.3704e-06, 0.0, -2.86379e-07, 0.0, 7.05873e-09, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 5.57175e-03, 0.0, -7.21704e-04, 0.0, 7.07813e-05, 0.0, -3.96059e-06, 0.0, 8.81697e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 5.7573e-03, 0.0, -1.2175e-03, 0.0, 1.28033e-04, 0.0, -7.58125e-06, 0.0, 1.92122e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -5.82839e-04, 0.0, -8.963e-04, 0.0, 7.20495e-04, 0.0, -2.60024e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, 1.59966e-03, 0.0, 5.9305e-04, 0.0, -7.91491e-05, 0.0, -2.12089e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -1.76491e-03, 0.0, 2.58565e-04, 0.0, -2.52931e-05, 0.0, 3.68661e-06, 0.0, -2.82535e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -1.87823e-02, 0.0, 4.18767e-03, 0.0, -6.00738e-04, 0.0, 5.23804e-05, 0.0, -1.87315e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
