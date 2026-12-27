"""US9195031B2/example-6: miniature camera lens, 5 elements, 3.42 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 3.42 / 2.25
HALF_FIELD = 37.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.185, None),  # 1: stop
    (1.433, 0.526, (1.544, 55.57)),
    (9.744, 0.05, None),
    (14.565, 0.227, (1.635, 23.97)),
    (3.073, 0.332, None),  # 5
    (4.776, 0.342, (1.544, 55.57)),
    (4.75, 0.314, None),
    (-3.361, 0.542, (1.544, 55.57)),
    (-0.824, 0.217, None),
    (-17.345, 0.395, (1.535, 56.16)),  # 10
    (1.021, 0.25, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.778, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.1884, -1.983e-02, 3.925e-02, -1.824e-01, 1.898e-02, 4.155e-01, -5.683e-01),
    3: (0.0, -3.297e-01, 1.139e+00, -3.671e+00, 6.682e+00, -6.713e+00, 2.721e+00),
    4: (0.0, -3.758e-01, 1.574e+00, -4.267e+00, 7.08e+00, -6.724e+00, 2.842e+00),
    5: (-2.54, -1.109e-01, 7.317e-01, -1.313e+00, 1.65e+00, -1.373e+00, 6.327e-01),
    6: (0.0, -2.313e-01, 4.753e-02, -1.595e-02, 4.694e-03, 5.659e-02, -7.73e-02),
    7: (0.0, -1.435e-01, -8.709e-03, -1.635e-01, 3.419e-01, -3.612e-01, 1.424e-01),
    8: (0.0, 1.494e-02, 3.304e-02, -7.027e-02, -6.856e-04, 0.0, 0.0),
    9: (-3.482, -1.297e-01, 1.068e-01, -3.537e-03, -9.146e-03, -2.653e-03, 1.297e-03),
    10: (0.0, -1.157e-01, 2.83e-02, 6.151e-03, -3.397e-03, 4.998e-04, -2.479e-05),
    11: (-7.586, -1.091e-01, 4.675e-02, -1.59e-02, 3.329e-03, -4.084e-04, 2.282e-05),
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
