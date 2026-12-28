"""US9122040B2/table-1: wide-angle lens, 12 elements, 4.4 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 4.4 / 1.4
HALF_FIELD = 50.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.831, 3.0, (1.6935, 53.2)),  # 1
    (14.514, 6.441, None),
    (49.084, 2.0, (1.72916, 54.7)),
    (9.668, 2.5, None),
    (26.565, 1.4, (1.7725, 49.6)),  # 5
    (9.84, 6.749, None),
    (2347.999, 1.694, (1.51742, 52.2)),
    (16.068, 3.742, (1.8061, 33.3)),
    (553.547, 0.02, None),
    (29.029, 2.155, (1.755, 52.3)),  # 10
    (608.326, 0.1, None),
    (18.073, 2.968, (1.48749, 70.4)),
    (-44.066, 2.869, None),
    (0.0, 3.581, None),  # 14: stop
    (-11.026, 0.8, (1.74077, 27.8)),  # 15
    (20.852, 2.796, (1.497, 81.6)),
    (-12.164, 0.1, None),
    (12.234, 3.43, (1.85135, 40.1)),
    (-24.722, 1.455, None),
    (145.412, 0.8, (1.90366, 31.3)),  # 20
    (6.87, 3.92, (1.58913, 61.2)),
    (-21.184, 3.419, None),
    (0.0, 1.05, (1.51633, 64.1)),
    (0.0, 2.549759, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.729e-05, -2.347e-07, 3.8e-10),
    2: (0.0, 9.764e-05, 5.34e-08, -3.798e-09),
    18: (0.0, -9.27e-05, 8.367e-07, 0.0),
    19: (0.0, 1.505e-04, 1.694e-07, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
