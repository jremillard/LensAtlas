"""US9110231B2/embodiment-8: camera lens, 9 elements, 1 mm, f/2.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1 / 2.71
HALF_FIELD = 43.724

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.0009, 0.0515, (1.525, 70.3)),  # 1
    (0.4142, 0.23, None),
    (-1.363, 0.0344, (1.69895, 30)),
    (-3.9579, 0.0043, None),
    (0.9411, 0.088, (1.8042, 46.5)),  # 5
    (-2.6809, 0.0644, None),
    (0.0, 0.1074, None),  # 7: stop
    (-2.0351, 0.0429, (1.68893, 31.1)),
    (0.3827, 0.2197, (1.91082, 35.2)),
    (-1.2206, 0.1797, None),  # 10
    (-0.7253, 0.0472, (2.00178, 19.3)),
    (-11.0321, 0.0043, None),
    (19.1133, 0.0833, (1.8042, 46.5)),
    (-1.9278, 0.1523, None),
    (10.0227, 0.2461, (2.001, 29.1)),  # 15
    (-1.1065, 0.0889, None),
    (-1.0925, 0.0515, (1.69895, 30)),
    (-7.0575, 0.492025, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 5.45151e-02, 2.45062e+01, -4.60967e+02, 4.77007e+03, -1.48213e+04),
    8: (0.0, 2.73912e-01, 7.42251e+00, -2.3629e+02, 3.56354e+03, -2.46044e+04),
    11: (0.0, -1.99685e+00, 8.49723e+00, -6.37756e+02, 8.78338e+03, -5.93783e+04),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
