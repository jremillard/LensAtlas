"""US10976522B2/table-16: wide-angle lens, 6 elements, 10.5 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 10.5 / 2.8
HALF_FIELD = 47.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.67, 7.519, (1.55332, 71.7)),  # 1
    (5.65, 1.402, None),
    (50.839, 2.076, (1.82115, 24.1)),
    (13.311, 5.47, None),
    (0.0, 0.1, None),  # 5: stop
    (5.673, 1.5, (1.55332, 71.7)),
    (481.627, 0.1, None),
    (14.979, 1.645, (1.55032, 75.5)),
    (-14.979, 0.7, (1.80518, 25.5)),
    (13.019, 0.1, None),  # 10
    (5.813, 2.954, (1.55332, 71.7)),
    (-5.749, 2.055, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, -3.80056e-04, -4.68585e-05, 0.0, 1.6373e-06, 0.0, -1.16499e-06, 0.0, 5.1715e-08, 0.0, -9.99113e-10, 0.0, 8.12299e-12, 0.0, -9.59135e-15, 0.0, -1.31691e-16),
    2: (-1.0, -3.05202e-03, 9.11228e-04, 0.0, -2.25029e-04, 0.0, 7.07205e-06, 0.0, 1.41834e-06, 0.0, -1.0988e-07, 0.0, 2.23537e-09, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 8.27426e-03, 0.0, -1.03965e-03, 0.0, 7.7708e-05, 0.0, -3.09459e-06, 0.0, 5.00864e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 1.00936e-02, 0.0, -2.07292e-03, 0.0, 2.02109e-04, 0.0, -1.02253e-05, 0.0, 2.10735e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -1.86732e-03, 0.0, 8.29552e-04, 0.0, 2.46472e-04, 0.0, -5.28461e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, 8.76462e-04, 0.0, 8.31948e-04, 0.0, 1.18117e-05, 0.0, -9.06662e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -2.17872e-03, 0.0, -1.56166e-04, 0.0, 1.14937e-04, 0.0, -1.13989e-05, 0.0, 3.56844e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -1.89998e-02, 0.0, 5.03376e-03, 0.0, -8.23333e-04, 0.0, 7.83692e-05, 0.0, -2.82353e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
