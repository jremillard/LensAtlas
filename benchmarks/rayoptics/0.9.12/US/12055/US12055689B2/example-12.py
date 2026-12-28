"""US12055689B2/example-12: wide-angle lens, 7 elements, 4.9 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 4.9 / 1.8
HALF_FIELD = 46.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-41.5555, 0.3166, (1.671, 19.24)),  # 1
    (-279.3338, 0.03, None),
    (2.5315, 0.6285, (1.535, 55.69)),
    (5.046, 0.1423, None),
    (0.0, 0.3134, None),  # 5: stop
    (26.0376, 0.7996, (1.535, 55.69)),
    (-4.5777, 0.5936, None),
    (-2.5269, 0.5321, (1.671, 19.24)),
    (-6.9867, 0.0693, None),
    (28.304, 0.7716, (1.535, 55.69)),  # 10
    (-3.6082, 0.03, None),
    (2.0779, 0.45, (1.614, 25.59)),
    (2.0935, 0.7604, None),
    (3.7879, 0.5227, (1.535, 55.69)),
    (1.6566, 0.4918, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.5373, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 3.817283e-02, -1.524347e-02, 1.43633e-02, -7.552914e-03, 8.444815e-04, 1.089678e-03, -5.851473e-04, 1.187876e-04, -8.963197e-06),
    2: (0.0, 2.889756e-02, 3.305188e-02, -7.390227e-02, 1.090573e-01, -1.016239e-01, 5.883646e-02, -2.046411e-02, 3.906358e-03, -3.146287e-04),
    3: (0.4730694, -3.190996e-02, 4.556643e-02, -7.313682e-02, 7.610354e-02, -3.719632e-02, -5.866157e-03, 1.644402e-02, -7.318723e-03, 1.107833e-03),
    4: (5.257816, -2.055024e-02, -8.836908e-02, 3.341716e-01, -7.068172e-01, 9.198322e-01, -7.473258e-01, 3.706571e-01, -1.029295e-01, 1.236689e-02),
    6: (0.0, -3.448967e-02, 2.052993e-02, -1.030067e-01, 2.016128e-01, -2.421059e-01, 1.748111e-01, -7.298319e-02, 1.554553e-02, -1.165207e-03),
    7: (1.616679, -3.572994e-02, -6.040534e-03, -2.545756e-02, 6.825541e-02, -9.125533e-02, 7.075246e-02, -3.217249e-02, 7.945545e-03, -8.262379e-04),
    8: (0.6998803, -4.480331e-02, -1.174488e-03, 7.810472e-02, -1.418487e-01, 1.425438e-01, -8.27728e-02, 2.78545e-02, -5.066077e-03, 3.8606e-04),
    9: (6.518511, -9.056803e-02, 9.596161e-02, -8.772521e-02, 4.53677e-02, -9.568333e-03, -9.973115e-04, 9.176541e-04, -1.722038e-04, 1.124219e-05),
    10: (0.0, -1.261702e-02, 8.506815e-02, -1.047407e-01, 6.598649e-02, -2.537321e-02, 6.154941e-03, -9.156573e-04, 7.534473e-05, -2.580862e-06),
    11: (0.2693664, 1.981531e-02, 3.685286e-02, -2.667501e-02, 7.386336e-03, -6.196071e-04, -1.287297e-04, 3.643716e-05, -3.377511e-06, 1.138936e-07),
    12: (-10.0, 5.437689e-02, -5.750817e-02, 2.648116e-02, -8.295941e-03, 1.527733e-03, -1.377753e-04, 2.171877e-06, 5.048804e-07, -2.575686e-08),
    13: (-2.214906, -2.676709e-02, -5.047163e-03, 4.018072e-03, -1.587528e-03, 3.626823e-04, -4.751016e-05, 3.540567e-06, -1.399859e-07, 2.28301e-09),
    14: (-0.1331573, -1.544733e-01, 5.12811e-02, -1.222761e-02, 2.183055e-03, -2.727931e-04, 2.253397e-05, -1.165392e-06, 3.415244e-08, -4.333101e-10),
    15: (-5.116391, -7.484566e-02, 2.65658e-02, -6.597897e-03, 1.117004e-03, -1.246285e-04, 8.890115e-06, -3.876097e-07, 9.379149e-09, -9.634059e-11),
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
