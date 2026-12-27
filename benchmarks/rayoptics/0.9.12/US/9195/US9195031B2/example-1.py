"""US9195031B2/example-1: miniature camera lens, 5 elements, 3.8 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 3.8 / 2.25
HALF_FIELD = 37.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.235, None),  # 1: stop
    (1.432, 0.619, (1.544, 55.57)),
    (-14.874, 0.052, None),
    (-55.294, 0.2, (1.635, 23.97)),
    (2.76, 0.486, None),  # 5
    (56.649, 0.258, (1.635, 23.97)),
    (16.286, 0.331, None),
    (-2.857, 0.651, (1.544, 55.57)),
    (-0.843, 0.309, None),
    (-8.284, 0.26, (1.535, 56.16)),  # 10
    (1.158, 0.26, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.811, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.831, 2.334e-01, -1.844e-01, 1.105e-01, -1.388e-02, -6.347e-02, -1.738e-02),
    3: (0.0, -1.858e-02, 5.007e-02, -2.637e-01, 3.515e-01, -3.106e-01, 1.012e-01),
    4: (-99.0, 2.375e-02, 4.92e-02, 1.488e-01, -6.387e-01, 8.081e-01, -3.081e-01),
    5: (5.796, 3.157e-03, 9.589e-02, 4.166e-02, -2.691e-01, 3.053e-01, -3.097e-02),
    6: (0.0, -2.182e-01, -1.771e-01, 3.096e-01, -1.79e-01, 1.122e-02, 0.0),
    7: (-99.0, -1.909e-01, -8.49e-02, 1.294e-01, -3.598e-02, 1.402e-02, 0.0),
    8: (2.466, -4.322e-02, 7.305e-02, -1.622e-01, 2.009e-01, -9.625e-02, 1.597e-02),
    9: (-3.422, -1.384e-01, 1.347e-01, -8.579e-02, 4.229e-02, -1e-02, 5.431e-04),
    10: (0.0, -8.677e-03, -2.075e-02, 8.57e-03, -6.229e-04, -1.231e-04, 1.525e-05),
    11: (-9.035, -6.554e-02, 1.597e-02, -4.766e-03, 9.705e-04, -1.212e-04, 7.192e-06),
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
