"""US9494773B2/embodiment-3: miniature camera lens, 5 elements, 3.894 mm, f/2.58. RayOptics 0.9.12.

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
EPD = 3.894 / 2.58
HALF_FIELD = 35.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.145, None),  # 1: stop
    (1.644, 0.559, (1.5441, 55.98)),
    (-4.408, 0.025, None),
    (-12.995, 0.3, (1.5837, 30.13)),
    (2.092, 0.476, None),  # 5
    (-100.0, 0.422, (1.5441, 55.98)),
    (-3.312, 0.157, None),
    (-1.383, 0.324, (1.5441, 55.98)),
    (-1.555, 0.234, None),
    (2.286, 0.872, (1.5441, 55.98)),  # 10
    (1.405, 0.3, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.796, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.829, 2.742e-02, 1.508e-02, -6.244e-02, -7.095e-02, -3.371e-02, 0.0, 0.0),
    3: (18.41, 9.983e-02, -2.726e-01, 2.116e-01, -1.273e-01, -8.438e-02, 0.0, 0.0),
    4: (0.0, 3.71e-02, -2.474e-02, -1.994e-01, 1.627e-01, -2.463e-02, 0.0, 0.0),
    5: (2.083, -5.179e-02, 2.326e-01, -3.869e-01, 2.928e-01, -1.143e-01, 0.0, 0.0),
    6: (0.0, -1.049e-01, -2.892e-02, 1.664e-01, -7.478e-02, -3.46e-02, 1.437e-02, 0.0),
    7: (0.0, -5.744e-02, -6.743e-02, 1.115e-01, -3.441e-02, 1.717e-03, 1.073e-03, 0.0),
    8: (-6.274, 8.79e-02, -2.471e-02, -7.413e-02, 7.843e-02, -2.07e-02, 1.684e-04, 0.0),
    9: (-7.114, -6.626e-02, 1.513e-01, -1.642e-01, 8.818e-02, -1.837e-02, 5.565e-04, 0.0),
    10: (0.0, -2.589e-01, 6.441e-02, -4.409e-03, 1.314e-04, -5.543e-05, -1.046e-05, 0.0),
    11: (-2.675, -1.454e-01, 6.661e-02, -2.207e-02, 4.771e-03, -5.951e-04, 3.303e-05, -1.381e-07),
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
