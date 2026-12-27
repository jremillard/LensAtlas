"""US11573399B2/table-17: miniature camera lens, 3 elements, 1.719 mm, f/2.42. RayOptics 0.9.12.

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
EPD = 1.719 / 2.42
HALF_FIELD = 44.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.387, None),  # 1: stop
    (1.851, 0.387, (1.5444, 55.82)),
    (-3.719, 0.396, None),
    (-0.816, 0.235, (1.5444, 55.82)),
    (-6.52, 0.114, None),  # 5
    (0.487, 0.526, (1.5444, 55.82)),
    (0.972, 0.822, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-19.117, 2.4402e-01, -3.0854e+00, 2.2643e+01, -1.5682e+02, 6.8645e+02, -1.6451e+03, 1.6053e+03, 0.0, 0.0),
    3: (59.485, -8.685e-02, -2.5844e+00, 5.4345e+01, -7.3964e+02, 6.4922e+03, -3.1434e+04, 6.4035e+04, 0.0, 0.0),
    4: (-19.008, -4.556e+00, 5.6844e+01, -8.8965e+02, 1.0344e+04, -7.8283e+04, 3.8051e+05, -1.1317e+06, 1.8575e+06, -1.2818e+06),
    5: (27.304, -8.0612e+00, 9.1361e+01, -8.9452e+02, 6.1966e+03, -2.8405e+04, 8.3518e+04, -1.4767e+05, 1.3876e+05, -5.0848e+04),
    6: (-8.8844, -1.6635e-02, -3.1504e+00, 1.2561e+01, -2.6082e+01, 3.3444e+01, -2.7341e+01, 1.3886e+01, -3.9893e+00, 4.9468e-01),
    7: (-0.82602, -7.0676e-01, 1.392e-01, 1.5014e+00, -3.7869e+00, 4.7469e+00, -3.5133e+00, 1.55e+00, -3.7873e-01, 3.9654e-02),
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
