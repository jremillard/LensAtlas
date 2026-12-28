"""US12591114B2/table-5: camera lens, 7 elements, 15.87 mm, f/1.679. RayOptics 0.9.12.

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
EPD = 15.87 / 1.679
HALF_FIELD = 15.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-16.1545, 1.5, (1.64, 34.47)),  # 1
    (29.3143, 1.325, None),
    (22.4413, 3.5, (1.69, 31.08)),
    (-70.5212, 0.9161, None),
    (0.0, 0.1, None),  # 5: stop
    (17.665, 4.3217, (1.44, 95.1)),
    (-17.665, 1.7245, None),
    (8.9136, 4.0, (1.58, 59.46)),
    (194.9548, 0.8, (1.69, 31.16)),
    (7.0895, 2.146, None),  # 10
    (8.6147, 3.8638, (1.68, 55.56)),
    (14.0321, 1.9701, None),
    (-76.4746, 1.733, (1.69, 31.08)),
    (32.1216, 2.9441, None),
    (0.0, 1.05, (1.52, 64.21)),  # 15
    (0.0, 0.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.8271e-05, 5.9776e-07, -3.4406e-08, 8.7411e-10, -5.812e-12, -4.3626e-14, 0.0),
    4: (0.0, 4.1503e-05, 2.7181e-07, 1.4009e-08, -1.1311e-09, 3.6539e-11, -3.9143e-13, 0.0),
    13: (99.0, -2.0074e-03, -2.9249e-05, 6.1365e-06, -8.2939e-07, 6.4084e-08, -2.5213e-09, 3.9531e-11),
    14: (-62.8703, -1.2996e-03, -5.061e-05, 9.4551e-06, -9.5569e-07, 5.7514e-08, -1.8419e-09, 2.4052e-11),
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
# From surface 14, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
