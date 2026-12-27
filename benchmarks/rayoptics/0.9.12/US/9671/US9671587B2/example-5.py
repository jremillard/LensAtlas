"""US9671587B2/example-5: miniature camera lens, 4 elements, 3.88 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.88 / 2.1
HALF_FIELD = 36.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.312, None),  # 1: stop
    (1.567, 0.534, (1.544, 55.57)),
    (-48.853, 0.03, None),
    (5.406, 0.19, (1.635, 23.91)),
    (1.924, 0.544, None),  # 5
    (0.0, 0.432, (1.535, 56.16)),
    (0.0, 0.326, None),
    (-6.941, 0.367, (1.544, 55.57)),
    (-1.516, 0.783, None),
    (-3.8, 0.388, (1.535, 56.16)),  # 10
    (2.532, 0.16, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.541, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.3238, 1.303e-03, -1.657e-02, 1.191e-02, -1.644e-02, 1.95e-02, -1.568e-02),
    3: (0.0, -7.482e-02, 3.419e-01, -6.905e-01, 8.565e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -2.154e-01, 6.084e-01, -1.009e+00, 1.144e+00, -7.857e-01, 2.355e-01),
    5: (-2.783, -9.312e-02, 3.238e-01, -3.404e-01, 2.918e-01, -1.589e-01, 5.025e-02),
    6: (0.0, -1.565e-01, 1.97e-02, -5.748e-02, 3.412e-02, -2.733e-02, 0.0),
    7: (0.0, -1.516e-01, -3.383e-02, -1.25e-02, -1.59e-03, 0.0, 0.0),
    8: (0.0, 1.055e-02, -3.004e-02, -2.477e-02, 9.263e-03, 1.102e-03, 0.0),
    9: (-4.28, -2.766e-02, 5.24e-02, -2.761e-02, 6.397e-03, -1.386e-04, 0.0),
    10: (0.0, -6.504e-02, 1.142e-02, 3.132e-03, -7.375e-04, 3.586e-05, 0.0),
    11: (-11.23, -6.758e-02, 2.173e-02, -6.288e-03, 1.014e-03, -8.117e-05, 2.424e-06),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
