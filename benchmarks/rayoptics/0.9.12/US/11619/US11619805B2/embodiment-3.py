"""US11619805B2/embodiment-3: miniature camera lens, 6 elements, 5.475 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.475 / 1.9
HALF_FIELD = 39.305

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.567, None),  # 1: stop
    (1.957, 0.865, (1.5444, 55.82)),
    (8.065, 0.104, None),
    (5.201, 0.25, (1.67, 19.39)),
    (3.09, 0.479, None),  # 5
    (19.698, 0.4, (1.5844, 28.22)),
    (15.817, 0.175, None),
    (-30.289, 0.4, (1.64, 23.54)),
    (-24.75, 0.288, None),
    (-13.575, 0.733, (1.5444, 55.82)),  # 10
    (-4.175, 0.583, None),
    (4.213, 0.972, (1.5346, 55.69)),
    (1.772, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.407, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.80105, 5.7482e-03, 5.0583e-02, -1.2894e-01, 1.9601e-01, -1.8124e-01, 1.0447e-01, -3.7004e-02, 7.4477e-03, -6.6532e-04),
    3: (0.0, -7.3446e-02, 1.6349e-01, -3.4331e-01, 5.3155e-01, -5.4567e-01, 3.5764e-01, -1.4373e-01, 3.2231e-02, -3.0948e-03),
    4: (0.0, -1.0155e-01, 2.0769e-01, -4.1227e-01, 7.204e-01, -8.542e-01, 6.4553e-01, -2.9725e-01, 7.6127e-02, -8.34e-03),
    5: (0.0, -4.4854e-02, 1.2758e-01, -2.9949e-01, 6.7675e-01, -9.6576e-01, 8.6146e-01, -4.7159e-01, 1.4864e-01, -2.0862e-02),
    6: (0.0, -7.5054e-02, 1.0697e-01, -3.0844e-01, 5.9165e-01, -7.4676e-01, 5.9704e-01, -2.8707e-01, 7.5823e-02, -8.3443e-03),
    7: (0.0, -1.1282e-01, 1.0402e-01, -2.1232e-01, 2.8551e-01, -2.3325e-01, 1.0959e-01, -2.0563e-02, -2.4578e-03, 1.0832e-03),
    8: (0.0, -1.2125e-01, 9.0208e-02, -1.403e-01, 1.7673e-01, -1.3677e-01, 7.5523e-02, -2.8868e-02, 6.4296e-03, -6.0803e-04),
    9: (0.0, -9.2959e-02, 1.0287e-01, -1.3355e-01, 1.2881e-01, -7.7258e-02, 2.9614e-02, -7.1836e-03, 1.0037e-03, -6.1232e-05),
    10: (0.0, -5.2059e-02, 7.9568e-02, -8.3516e-02, 5.4669e-02, -2.5141e-02, 8.1974e-03, -1.7472e-03, 2.127e-04, -1.1072e-05),
    11: (0.0, -6.1135e-02, 8.0012e-02, -5.4296e-02, 2.4305e-02, -8.1015e-03, 2.0109e-03, -3.364e-04, 3.2544e-05, -1.3477e-06),
    12: (-1.0, -1.5022e-01, 7.7525e-02, -2.9543e-02, 7.5608e-03, -1.2495e-03, 1.3164e-04, -8.5497e-06, 3.1226e-07, -4.9123e-09),
    13: (-6.2811, -3.8449e-02, 1.3409e-02, -3.3995e-03, 5.7829e-04, -6.6973e-05, 5.2104e-06, -2.6015e-07, 7.5083e-09, -9.48e-11),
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
