"""US10712533B2/embodiment-2: miniature camera lens, 6 elements, 4.216 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.216 / 1.9
HALF_FIELD = 39.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.285, None),  # 1: stop
    (2.055, 0.571, (1.69, 58.49)),
    (2.985, 0.143, None),
    (6.334, 0.482, (2.0647, 70)),
    (42.123, 0.045, None),  # 5
    (6.395, 0.239, (2.0979, 30.23)),
    (2.952, 0.194, None),
    (6.8, 0.401, (1.532, 70)),
    (-11.137, 0.373, None),
    (-3.975, 0.431, (1.5129, 40)),  # 10
    (-5.808, 0.272, None),
    (1.412, 0.846, (1.5096, 40)),
    (1.274629, 0.597, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.593, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.059461, -1.1311085e-02, 8.978892e-03, -1.2808262e-02, 1.3874996e-02, -1.0197956e-02, 3.909361e-03, -7.93161e-04),
    3: (3.5502, -2.3010001e-02, -4.6313648e-02, 4.0168427e-02, 7.122032e-03, -1.2528271e-02, 3.67802e-03, -1.413145e-03),
    4: (6.8035, 2.2345937e-02, -3.9227911e-02, 3.350524e-03, 4.3243737e-02, -2.3085865e-02, -4.60754e-05, 6.35863e-04),
    5: (917.71, -2.86853e-03, 1.6980174e-02, -1.2641394e-01, 7.4315743e-02, 1.4598092e-02, -1.4764432e-02, 3.50768e-04),
    6: (17.078, -1.0872706e-01, 6.902345e-03, -3.5583759e-02, -3.140606e-02, 8.673287e-02, -3.1468572e-02, 6.35357e-06),
    7: (-22.82, -2.3677221e-02, 3.9452785e-02, -1.2501313e-01, 1.9727636e-01, -1.2948918e-01, 3.283208e-02, 9.19123e-04),
    8: (-469.79, -1.60793e-02, -1.420782e-02, 6.2281939e-02, -5.8748137e-02, 5.84863e-04, 2.7782415e-02, -1.1809967e-02),
    9: (62.509, -2.6253538e-02, -7.666054e-02, 1.2777034e-01, -9.7442875e-02, 4.1816482e-02, -7.079962e-03, -1.295e-04),
    10: (-49.869, 8.5948125e-02, -2.9913e-01, 3.9745747e-01, -4.3688253e-01, 3.0549992e-01, -1.1593739e-01, 1.8021651e-02),
    11: (8.578, -1.3803823e-01, 2.1351131e-01, -2.6200357e-01, 1.7477391e-01, -6.5133815e-02, 1.27e-02, -9.71e-04),
    12: (-7.388, -1.3803823e-01, 2.9312279e-02, -3.518142e-03, 2.13003e-05, 4.24e-05, 2.5e-06, -8.96e-07),
    13: (-4.3347, -1.2338294e-01, 1.7019047e-02, -2.70741e-03, 1.80711e-04, 2.23e-06, -7.48e-07, 1.35e-08),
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
