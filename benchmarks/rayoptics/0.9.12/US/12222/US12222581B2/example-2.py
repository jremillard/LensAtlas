"""US12222581B2/example-2: miniature camera lens, 5 elements, 3.72 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.72 / 2
HALF_FIELD = 39.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.36, None),  # 1: stop
    (1.2708, 0.5874, (1.535, 55.69)),
    (6.7237, 0.0605, None),
    (7.5138, 0.1818, (1.661, 20.37)),
    (2.6622, 0.3639, None),  # 5
    (-64.7971, 0.2795, (1.614, 25.59)),
    (-18.5604, 0.4865, None),
    (-6.9908, 0.4898, (1.535, 55.69)),
    (-1.4223, 0.2536, None),
    (-10.334, 0.493, (1.535, 55.69)),  # 10
    (1.3953, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.5848, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.681454, 2.00259e-02, 1.928205e-01, -7.164505e-01, 1.606966e+00, -2.035991e+00, 1.373484e+00, -4.241757e-01, 0.0, 0.0),
    3: (3.773666, -3.683668e-02, -1.145835e+00, 6.455213e+00, -1.686276e+01, 2.393143e+01, -1.793817e+01, 5.541887e+00, 0.0, 0.0),
    4: (-14.84195, -8.386084e-02, -8.930117e-01, 6.954985e+00, -1.999418e+01, 3.043325e+01, -2.41796e+01, 7.920066e+00, 0.0, 0.0),
    5: (3.611762, -2.020477e-02, -3.026823e-01, 3.971371e+00, -1.339128e+01, 2.430755e+01, -2.287393e+01, 9.12551e+00, 0.0, 0.0),
    6: (0.0, -1.89702e-01, -1.22086e-01, 6.793398e-01, -2.116079e+00, 3.597545e+00, -3.070937e+00, 1.281882e+00, 0.0, 0.0),
    7: (13.45107, -1.730784e-01, 1.265224e-01, -6.713836e-01, 1.652057e+00, -2.205513e+00, 1.589519e+00, -4.263115e-01, 0.0, 0.0),
    8: (-86.66258, 3.520168e-02, -2.376705e-01, 1.440507e-01, 2.312053e-01, -5.847606e-01, 5.271167e-01, -2.344631e-01, 5.151836e-02, -4.474406e-03),
    9: (-5.292544, -3.703843e-02, -9.956345e-02, 1.363385e-01, -6.037314e-02, 2.28887e-02, -1.700146e-02, 8.511704e-03, -1.969446e-03, 1.701966e-04),
    10: (9.991145, -2.907995e-01, 9.289225e-02, 1.064997e-01, -9.937681e-02, 3.743879e-02, -7.643431e-03, 8.595529e-04, -4.721221e-05, 8.25587e-07),
    11: (-7.901635, -1.803371e-01, 1.294682e-01, -7.195563e-02, 2.986948e-02, -9.070804e-03, 1.911996e-03, -2.605055e-04, 2.036921e-05, -6.862909e-07),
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
