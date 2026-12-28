"""US10976522B2/table-21: wide-angle lens, 6 elements, 11 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 11 / 2.8
HALF_FIELD = 47.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.829, 7.732, (1.55332, 71.7)),  # 1
    (6.183, 1.325, None),
    (64.504, 2.223, (1.82115, 24.1)),
    (14.108, 5.307, None),
    (0.0, 0.18, None),  # 5: stop
    (5.843, 1.326, (1.55332, 71.7)),
    (30.876, 0.1, None),
    (12.836, 1.6, (1.55032, 75.5)),
    (-13.093, 0.7, (1.92119, 24)),
    (30.572, 0.1, None),  # 10
    (6.037, 3.012, (1.55332, 71.7)),
    (-6.765, 2.055, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, -6.07307e-04, -6.73968e-07, 0.0, 2.28553e-06, 0.0, -1.18627e-06, 0.0, 5.1962e-08, 0.0, -9.79625e-10, 0.0, 7.92505e-12, 0.0, -1.38974e-14, 0.0, -8.49025e-17),
    2: (-1.0, -4.48173e-03, 1.88495e-03, 0.0, -3.12348e-04, 0.0, 1.27492e-05, 0.0, 1.38634e-06, 0.0, -1.1541e-07, 0.0, 2.30718e-09, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 8.18262e-03, 0.0, -1.01357e-03, 0.0, 7.75466e-05, 0.0, -3.11619e-06, 0.0, 4.97278e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 1.014e-02, 0.0, -2.0325e-03, 0.0, 1.96738e-04, 0.0, -9.93824e-06, 0.0, 2.04916e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -3.07212e-03, 0.0, 8.04937e-03, 0.0, -1.20644e-02, 0.0, 8.50351e-03, 0.0, -2.42048e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, 1.65885e-03, 0.0, -3.49008e-04, 0.0, 1.1675e-03, 0.0, -5.18442e-04, 0.0, 4.86992e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -1.74966e-03, 0.0, -1.58221e-04, 0.0, 1.00942e-04, 0.0, -8.96702e-06, 0.0, 2.37046e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -2.10257e-02, 0.0, 5.31297e-03, 0.0, -8.43334e-04, 0.0, 7.78481e-05, 0.0, -2.74338e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
