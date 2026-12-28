"""US7751128B2/example-2: wide-angle lens, 3 elements, 2.06 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 2.06 / 2.8
HALF_FIELD = 54.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-57.234, 0.9, (1.56384, 60.31)),  # 1
    (2.306, 2.3, None),
    (1694.562, 1.3, (1.5834, 30.23)),
    (-3.0, 1.32, None),
    (0.0, 1.06, None),  # 5: stop
    (-24.877, 1.07, (1.53048, 55.72)),
    (-1.924, 1.5, None),
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 1.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.17911479e-03, 2.4608103235e-03, -9.69586913443e-04, 1.87578094609e-04),
    4: (0.0, 2.24820452568e-02, -2.67950619e-03, 7.66535990629e-05, 1.14811227355e-04),
    6: (0.0, -3.49790657e-03, -1.19380849927e-02, 3.31416138898e-02, -8.63721527112e-03),
    7: (0.0, 1.61037276e-02, 1.17865095923e-02, -7.3996909961e-03, 6.41080451032e-03),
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
