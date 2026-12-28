"""US9513463B2/embodiment-1: miniature camera lens, 4 elements, 1.53 mm. RayOptics 0.9.12.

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
EPD = 1.53 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 40.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.443, 0.475, (1.545, 56.1)),  # 1: stop
    (-1.339, 0.03, None),
    (16.227, 0.2, (1.64, 23.2)),
    (1.366, 0.157, None),
    (-1.844, 0.448, (1.545, 56.1)),  # 5
    (-0.766, 0.03, None),
    (0.755, 0.332, (1.545, 56.1)),
    (0.459, 0.228, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.292, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.55, -6.52e-01, 7.12e+00, -9.16e+01, 3.55e+02, -4e-05, 2.7e-08),
    2: (3.69, -5.43e-03, -2.42e+00, 4.05e+01, -1.33e+02, -4.51e+00, -2.9e-06),
    3: (0.0, -5.05e-01, -1.18e+00, 2.46e+01, -2.33e+01, -1.74e+02, 4.69e+01),
    4: (0.32, 1.06e-01, -2.59e+00, 5.26e+00, 2.82e+01, -8.67e+01, 3.04e+00),
    5: (8.14, 1.83e+00, -4.29e+00, 6.31e+00, 4.36e+00, -1.94e+01, 3.94e+01),
    6: (-1.19, -1.82e-01, 3.3e+00, -9.2e+00, 1.19e+01, 1.63e+00, -7.54e+00),
    7: (-6.25, -9.47e-01, 7.23e-01, -3.58e-01, -1.68e-01, 8.61e-01, -4.95e-01),
    8: (-2.89, -8.54e-01, 1.43e+00, -1.73e+00, 1.25e+00, -4.9e-01, 6.87e-02),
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
