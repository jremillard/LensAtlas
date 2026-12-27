"""US10429616B2/example-2: miniature camera lens, 5 elements, 3.98 mm, f/2.23. RayOptics 0.9.12.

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
EPD = 3.98 / 2.23
HALF_FIELD = 38.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.24, None),  # 1: stop
    (1.56056, 0.583, (1.544, 55.57)),
    (26.80109, 0.023, None),
    (8.73695, 0.24, (1.65, 21.54)),
    (2.70027, 0.363, None),  # 5
    (34.57651, 0.441, (1.535, 55.66)),
    (-200.0, 0.442, None),
    (-8.77001, 0.579, (1.535, 55.66)),
    (-1.1486, 0.281, None),
    (-2.53481, 0.555, (1.535, 55.66)),  # 10
    (1.75621, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.43179, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 7.240529e-03, -6.336851e-02, 1.308109e-01, -1.169101e-01, 0.0, 0.0, 0.0),
    3: (0.0, -1.563956e-01, 6.364296e-01, -1.073601e+00, 5.223934e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.597128e-01, 7.156695e-01, -1.076893e+00, 4.062211e-01, 1.252621e-01, 0.0, 0.0),
    5: (-5.068472, 2.636697e-03, 2.015644e-01, -1.236456e-01, -1.053361e-01, 1.56551e-01, 0.0, 0.0),
    6: (0.0, -1.339025e-01, -1.440998e-02, 7.493373e-02, -6.358959e-02, 6.984236e-02, 0.0, 0.0),
    7: (0.0, -1.028082e-01, -7.327623e-02, 9.48524e-02, -8.553052e-02, 5.216489e-02, 0.0, 0.0),
    8: (0.0, 7.60014e-03, 1.57624e-03, -5.58043e-02, 2.997161e-02, -9.57449e-03, 2.239293e-03, -6.577247e-05),
    9: (-5.771409, -1.42715e-01, 2.667844e-01, -2.307502e-01, 1.172813e-01, -3.535014e-02, 5.849207e-03, -4.157181e-04),
    10: (0.0, -2.693519e-02, 1.811724e-02, 8.583729e-04, -9.856002e-04, 1.270532e-04, -3.483129e-06, -5.429639e-08),
    11: (-13.59327, -6.61227e-02, 2.484268e-02, -7.31251e-03, 1.239458e-03, -1.144278e-04, 3.41644e-06, 1.513706e-07),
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
