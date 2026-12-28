"""US11385445B2/example-1: wide-angle lens, 5 elements, 6 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.9984, 2.0473, (1.80998, 40.9)),  # 1
    (3.5491, 3.4891, None),
    (-6.1717, 3.2659, (1.68948, 31)),
    (-6.2468, 1.9333, None),
    (0.0, 2.024, None),  # 5: stop
    (6.3303, 5.5988, (1.618, 63.4)),
    (-9.7381, 0.6958, None),
    (-6.2704, 0.9386, (1.94595, 18)),
    (-19.504, 0.6784, None),
    (7.5595, 2.7994, (1.55332, 71.7)),  # 10
    (120.2816, 0.0, None),
    (0.0, 0.35, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 3.8833, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.07482, -2.59349e-03, -6.52845e-05, 3.00582e-06, 2.6497e-07, -1.38263e-08, 1.68143e-10, 4.23332e-13),
    2: (-2.08231, -3.08738e-03, 5.61324e-05, -9.17779e-05, 2.67058e-05, -3.35873e-06, 2.1077e-07, -5.23405e-09),
    3: (3.14225, 4.58808e-04, -3.64809e-05, 1.59276e-05, 2.2451e-06, -3.90622e-07, 4.71993e-08, 5.86261e-10),
    4: (0.729564, 2.23941e-04, -1.68856e-05, 4.94818e-06, -4.16775e-07, 2.92135e-08, 4.43208e-11, -5.92285e-11),
    10: (-1.78103, -6.04861e-04, -7.11562e-06, -1.20568e-06, -1.92762e-07, -9.26805e-09, 2.22427e-09, -7.45804e-11),
    11: (0.0, -1.10839e-03, 2.38457e-05, -2.9379e-06, -2.35991e-08, 8.07284e-09, -3.2219e-10, 1.73955e-11),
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
