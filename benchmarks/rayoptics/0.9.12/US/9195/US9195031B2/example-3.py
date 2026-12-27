"""US9195031B2/example-3: miniature camera lens, 5 elements, 3.8 mm, f/2.25. RayOptics 0.9.12.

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
    (1.415, 0.651, (1.544, 55.57)),
    (-17.597, 0.039, None),
    (-77.642, 0.2, (1.635, 23.97)),
    (2.684, 0.477, None),  # 5
    (45.56, 0.229, (1.635, 23.97)),
    (17.406, 0.306, None),
    (-2.707, 0.667, (1.544, 55.57)),
    (-0.856, 0.336, None),
    (-6.585, 0.26, (1.535, 56.16)),  # 10
    (1.26, 0.26, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.813, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.692, 2.441e-01, -1.796e-01, 1.266e-01, -2.4e-03, -6.365e-02, -1.738e-02),
    3: (0.0, 2.794e-02, 1.067e-02, -2.808e-01, 3.587e-01, -3.105e-01, 1.012e-01),
    4: (0.0, 4.981e-02, -1.114e-02, 1.041e-01, -6.256e-01, 8.081e-01, -3.081e-01),
    5: (5.541, 1.632e-03, 8.473e-02, -4.056e-03, -2.373e-01, 3.053e-01, -3.097e-02),
    6: (0.0, -2.213e-01, -1.538e-01, 2.846e-01, -1.661e-01, 1.128e-02, 0.0),
    7: (-33.89, -1.947e-01, -7.219e-02, 1.175e-01, -3.009e-02, 1.255e-02, 0.0),
    8: (1.749, -4.057e-02, 8.072e-02, -1.592e-01, 1.98e-01, -9.759e-02, 1.639e-02),
    9: (-3.338, -1.444e-01, 1.395e-01, -8.415e-02, 4.177e-02, -1.02e-02, 5.131e-04),
    10: (0.0, -3.639e-03, -2.071e-02, 8.567e-03, -6.468e-04, -1.254e-04, 1.597e-05),
    11: (-9.975, -6.512e-02, 1.644e-02, -4.967e-03, 1.003e-03, -1.212e-04, 6.876e-06),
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
