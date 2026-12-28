"""US11675161B2/embodiment-3: telephoto lens, 5 elements, 30 mm, f/3. RayOptics 0.9.12.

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
EPD = 30 / 3
HALF_FIELD = 5.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (8.541, 4.6, (1.544, 56.04)),
    (28.992, 4.5, None),
    (42.568, 2.6, (1.5233, 54.52)),
    (-5.185, 0.0, None),  # 5
    (-5.185, 2.363, (1.6614, 20.41)),
    (-18.373, 0.75, None),
    (-18.019, 2.62, (1.5345, 57.09)),
    (5.88, 3.0, None),
    (9.203, 2.65, (1.6614, 20.41)),  # 10
    (38.987, 6.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.26548, 7.3301e-05, 1.1891e-06, 7.1539e-08, -7.9572e-10, 8.4492e-12, 1.3235e-12, 3.754e-15, -1.4694e-15, 2.9984e-17),
    3: (32.421, -8.4568e-05, 1.3954e-06, -4.4457e-08, 4.5658e-09, -6.0081e-11, -1.8986e-11, -1.2596e-14, 6.6827e-14, -2.2921e-15),
    4: (-199.99, -2.2478e-04, -1.0526e-05, 1.9293e-06, -7.1067e-08, -2.4108e-09, 3.9814e-11, 7.4187e-12, 6.7467e-13, -3.4875e-14),
    5: (-0.099543, 2.4252e-03, -1.0743e-04, 1.676e-06, 5.5172e-07, -4.3693e-09, -1.3063e-09, -9.3112e-11, 1.6741e-12, 2.6123e-13),
    6: (-0.099543, 2.4252e-03, -1.0743e-04, 1.676e-06, 5.5172e-07, -4.3693e-09, -1.3063e-09, -9.3112e-11, 1.6741e-12, 2.6123e-13),
    7: (-5.6285, 5.0647e-04, -2.9629e-05, 2.638e-06, -1.6447e-08, 3.4223e-09, -6.2468e-10, 8.9699e-13, -2.8814e-12, 2.918e-13),
    8: (-43.35, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-0.68705, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-2.5933, -2.8722e-04, -1.2526e-05, 3.7596e-06, -4.7981e-07, 2.3049e-08, 1.0072e-09, -9.4856e-11, -4.9857e-12, 3.5674e-13),
    11: (-196.02, -2.9638e-04, -1.9819e-05, -1.939e-06, 5.9539e-07, -4.916e-08, -9.2062e-10, 3.9352e-10, -2.1141e-11, 2.3239e-13),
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
