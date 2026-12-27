"""US11215791B2/example-3: wide-angle lens, 6 elements, 2.75 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.75 / 2
HALF_FIELD = 59.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.446, (1.535, 55.66)),  # 1
    (9.3825, 0.698, None),
    (0.0, 0.066, None),  # 3: stop
    (4.6416, 0.28, (1.661, 20.37)),
    (3.7125, 0.093, None),  # 5
    (11.8295, 0.7, (1.535, 55.66)),
    (-1.8141, 0.03, None),
    (2.6939, 0.31, (1.661, 20.37)),
    (2.0042, 0.417, None),
    (-2.9368, 1.06, (1.535, 55.66)),  # 10
    (-0.9226, 0.046, None),
    (1.9009, 0.53, (1.661, 20.37)),
    (0.8011, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.7533, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 9.214298e-02, -3.312408e-02, 1.195351e-02, -2.643306e-03, 2.468751e-04, -7.156963e-05, 0.0, 0.0, 0.0),
    2: (0.0, 1.380865e-01, -3.141564e-02, -4.993581e-02, 9.607533e-02, -6.819072e-02, 1.557566e-02, -1.027423e-04, 0.0, 0.0),
    4: (0.0, -4.74035e-02, -2.204332e-01, 9.508273e-01, -3.071147e+00, 4.688785e+00, -2.929921e+00, 0.0, 0.0, 0.0),
    5: (0.0, -5.478252e-02, -5.112062e-02, -1.87504e-01, 7.622837e-01, -1.312145e+00, 1.11344e+00, -4.016943e-01, 0.0, 0.0),
    6: (0.0, -3.015971e-02, -4.870892e-02, -8.599946e-02, 3.679021e-01, -3.056033e-01, 8.473805e-02, 0.0, 0.0, 0.0),
    7: (0.009157978, -8.345837e-02, 1.400655e-01, -2.210234e-01, 1.044223e-01, 2.14364e-01, -3.507094e-01, 1.861043e-01, -2.69938e-02, 0.0),
    8: (0.0, -1.265343e-01, 1.008763e-01, -2.825173e-01, 5.454468e-01, -5.586033e-01, 3.128625e-01, -9.17214e-02, 1.086568e-02, 0.0),
    9: (0.0, -5.72628e-02, -8.235901e-02, 8.088846e-02, -2.732691e-03, -3.821406e-02, 2.51137e-02, -6.810034e-03, 6.941637e-04, 0.0),
    10: (0.0, 1.269416e-01, -6.57046e-02, 2.84778e-02, -1.756445e-02, 1.594151e-02, -7.596585e-03, 1.61401e-03, -1.257695e-04, 0.0),
    11: (-3.543688, -4.242743e-02, -5.258849e-03, 3.070406e-02, -2.447383e-02, 9.187076e-03, -3.987858e-04, -6.448188e-04, 1.585036e-04, -1.135824e-05),
    12: (-0.4599575, -1.445608e-01, 4.856457e-02, -3.383404e-02, 1.971669e-02, -8.075091e-03, 2.194339e-03, -3.768e-04, 3.736179e-05, -1.635393e-06),
    13: (-4.477877, -2.871384e-02, -8.466771e-03, 8.508272e-03, -3.591999e-03, 9.428475e-04, -1.627357e-04, 1.794189e-05, -1.148124e-06, 3.260287e-08),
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
