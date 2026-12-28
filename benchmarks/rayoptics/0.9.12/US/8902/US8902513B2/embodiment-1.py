"""US8902513B2/embodiment-1: miniature camera lens, 3 elements, 1.431 mm, f/2.43. RayOptics 0.9.12.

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
EPD = 1.431 / 2.43
HALF_FIELD = 35.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1175, None),  # 1: stop
    (0.44, 0.25, (1.5438, 55.57)),
    (1.002, 0.25, None),
    (-0.535, 0.18, (1.5438, 55.57)),
    (-0.572, 0.02, None),  # 5
    (2.233, 0.25, (1.5438, 55.57)),
    (1.257, 0.06, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.1, None),
    (0.0, 0.4, (1.5168, 64.2)),  # 10
    (0.0, 0.037, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.082, 1.54e+00, 1.846e+01, -1.391e+02, 1.077e+03, 0.0, 0.0),
    3: (2.009, 1.331e+00, -1.325e+01, 3.885e+02, -2.456e+03, 0.0, 0.0),
    4: (2.564, 3.955e+00, -1.783e+02, 4.741e+03, -6.095e+04, 3.195e+05, 0.0),
    5: (-1.204, -7.731e-01, -5.933e-01, -6.216e+01, 1.307e+03, -4.9e+03, 3.1e+01),
    6: (3.045, -3.304e+00, 1.175e+01, -2.103e+01, 2.777e+01, -3.234e+01, 2.084e+01),
    7: (-3.849, -2.202e+00, 5.552e+00, -1.297e+01, 1.872e+01, -2.197e+01, 1.776e+01),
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
