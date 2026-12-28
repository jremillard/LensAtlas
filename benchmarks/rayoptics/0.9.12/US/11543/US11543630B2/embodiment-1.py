"""US11543630B2/embodiment-1: miniature camera lens, 5 elements, 2.802 mm, f/2.23. RayOptics
0.9.12.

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
EPD = 2.802 / 2.23
HALF_FIELD = 44.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.199, None),  # 1: stop
    (0.932, 0.393, (1.545, 55.81)),
    (2.441, 0.055, None),
    (36.266, 0.19, (1.661, 20.53)),
    (7.026, 0.23, None),  # 5
    (5.273, 0.19, (1.661, 20.53)),
    (4.466, 0.355, None),
    (-2.833, 0.451, (1.545, 55.81)),
    (-0.822, 0.224, None),
    (-4.978, 0.239, (1.5346, 55.69)),  # 10
    (1.022, 0.281, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.467, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.4464, -2.141e-01, 4.1144e+00, -3.4144e+01, 1.5078e+02, -3.7351e+02, 4.679e+02, -2.3521e+02),
    3: (-7.0047, -5.4981e-01, 3.1813e+00, -4.8203e+01, 3.1429e+02, -1.0143e+03, 1.6305e+03, -1.0495e+03),
    4: (-103.3, -2.8722e-01, -1.0402e+00, 1.7274e+01, -7.5315e+01, 2.4642e+02, -4.9266e+02, 4.1395e+02),
    5: (88.175, -2.1972e-01, 6.2125e+00, -7.1355e+01, 5.9871e+02, -2.6249e+03, 5.7487e+03, -4.9596e+03),
    6: (-57.854, -6.618e-01, 1.8874e+00, -1.3571e+01, 7.0902e+01, -2.1509e+02, 3.5231e+02, -2.414e+02),
    7: (-71.521, -3.3313e-01, -7.0607e-01, 5.9713e+00, -2.2809e+01, 4.7836e+01, -4.9546e+01, 1.9747e+01),
    8: (4.6138, -7.6786e-02, -6.1047e-02, -5.9345e-02, 6.0939e-01, -3.2954e+00, 4.5523e+00, -1.8071e+00),
    9: (-0.79769, 5.5451e-01, -1.1856e+00, 2.7144e+00, -3.8039e+00, 3.068e+00, -1.3352e+00, 2.4214e-01),
    10: (-0.11944, -3.1047e-01, 4.0559e-01, -2.3167e-01, 7.2429e-02, -1.2869e-02, 1.2326e-03, -4.9887e-05),
    11: (-10.276, -2.2013e-01, 1.9099e-01, -1.1629e-01, 4.5494e-02, -1.0789e-02, 1.377e-03, -7.1289e-05),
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
