"""US9915803B2/example-1: camera lens, 7 elements, 1 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 1 / 2.88
HALF_FIELD = 38.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.4315, 0.0654, (1.57957, 53.74)),  # 1
    (0.5622, 0.4212, None),
    (0.6232, 0.1563, (1.7725, 49.62)),
    (1.3691, 0.1253, None),
    (0.0, 0.0641, None),  # 5: stop
    (0.935, 0.1303, (1.883, 40.66)),
    (-0.7187, 0.0327, (1.69895, 30.13)),
    (1.7751, 0.1252, None),
    (-0.5804, 0.0381, (1.69895, 30.13)),
    (2.0786, 0.1106, (1.755, 52.33)),  # 10
    (-1.3257, 0.0109, None),
    (-2.1853, 0.0817, (1.7905, 45.01)),
    (-0.9637, 0.7219, None),
    (0.0, 0.0997, (1.5168, 64.2)),
    (0.0, 0.0801, None),  # 15
    (0.0, 0.0381, (1.5168, 64.2)),
    (0.0, 0.0381, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 1.0347e+00, 3.05e+00, 6.072e+00, -3.0169e+01),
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
