"""US10678020B2/example-1: miniature camera lens, 5 elements, 4.95 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 4.95 / 2.3
HALF_FIELD = 18.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.7802, 0.9461, (1.544, 55.86)),  # 1
    (-4.4378, 0.04, None),
    (132.2669, 0.207, (1.661, 20.37)),
    (3.6, 0.217, None),
    (0.0, 0.3037, (1.535, 55.66)),  # 5: stop
    (0.0, 0.8258, None),
    (-3.0491, 0.2, (1.544, 55.86)),
    (-25.4216, 0.3156, None),
    (18.6788, 0.4452, (1.661, 20.37)),
    (-10.7156, 0.0861, None),  # 10
    (-5.4059, 0.3444, (1.535, 55.66)),
    (10.4162, 0.0101, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.7883, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.660269, 2.469511e-02, -2.04879e-03, -5.223881e-03, 6.233252e-03, -3.1547e-03, 6.571396e-04, 2.701078e-05),
    2: (-11.91489, 4.071218e-02, 2.749852e-02, -5.184218e-02, 2.015429e-02, 1.451411e-02, -1.343663e-02, 3.178197e-03),
    3: (0.0, 4.83322e-02, 9.043305e-02, -3.324224e-02, -1.853423e-01, 2.348367e-01, -9.39311e-02, 1.003331e-02),
    4: (-3.259898, 7.758519e-02, 1.14977e-01, 8.029382e-02, -2.760855e-01, -8.066624e-02, 3.979531e-01, -1.645744e-01),
    5: (0.0, 1.213871e-01, 7.901393e-02, -6.251477e-04, -1.546872e-01, 6.81954e-02, 0.0, 0.0),
    6: (0.0, 7.591957e-03, 3.698995e-02, -9.985825e-02, 2.330313e-02, -3.67421e-02, 0.0, 0.0),
    7: (8.641597, -2.237762e-01, 5.053168e-01, -2.231782e-01, -3.813308e-01, 1.329591e-01, 0.0, 0.0),
    8: (98.99756, -2.77863e-01, 5.307494e-01, 9.895047e-02, -6.893191e-01, 3.538492e-01, 0.0, 0.0),
    9: (0.0, -1.589417e-01, -3.055324e-01, 7.985743e-01, -9.772045e-01, 6.158385e-01, -1.462924e-01, 0.0),
    10: (71.14994, -7.262471e-02, -2.569834e-01, 4.225867e-01, -3.151506e-01, 1.230874e-01, -1.780764e-02, 0.0),
    11: (8.042867, -2.368421e-01, 3.005668e-01, -1.447787e-01, 4.210511e-02, -8.184242e-03, 0.0, 0.0),
    12: (45.66465, -2.547951e-01, 3.010466e-01, -2.104653e-01, 7.707323e-02, -1.245526e-02, 0.0, 0.0),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
