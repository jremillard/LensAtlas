"""US10082648B2/table-29: wide-angle lens, 6 elements, 6.26 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 6.26 / 1.6
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.259, 3.7, (1.80139, 45.5)),  # 1
    (2.71, 2.93, None),
    (-7.403, 2.822, (1.85135, 40.1)),
    (-6.754, -0.254, None),
    (0.0, 3.474, None),  # 5: stop
    (20.346, 3.422, (1.55032, 75.5)),
    (-10.46, 0.1, None),
    (10.851, 3.357, (1.65844, 50.9)),
    (-10.851, 1.0, (1.84666, 23.8)),
    (14.583, 1.285, None),  # 10
    (7.063, 2.861, (1.55332, 71.7)),
    (-83.869, 3.658, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -3.79799e-04, -1.13353e-05, -8.89522e-07, 4.73436e-08, -7.30848e-10, 3.84216e-12),
    2: (-1.0, 8.03159e-05, -2.27561e-04, 3.04046e-05, -3.87017e-06, 3.30234e-07, -8.3475e-09),
    3: (-1.0, -1.65137e-03, -1.8298e-04, 2.24647e-05, -2.69113e-06, 8.72112e-08, 0.0),
    4: (-1.0, -8.54271e-04, -4.96999e-05, 6.34259e-06, -6.66119e-07, 2.46417e-08, 0.0),
    11: (0.0, -2.44234e-04, 1.78643e-06, -9.03745e-08, -8.31728e-10, 0.0, 0.0),
    12: (0.0, -1.55469e-04, 2.18036e-05, -6.95018e-07, 7.8493e-09, 0.0, 0.0),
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
