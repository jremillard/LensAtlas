"""US11822051B2/table-7: camera lens, 7 elements, 12.8 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 12.8 / 3.5
HALF_FIELD = 14.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.9216, (1.6349, 23.9)),  # 1
    (0.0, 2.9216, (1.6349, 23.9)),
    (0.0, 2.2825, None),
    (12.23156, 1.2445, (1.66, 20.4)),
    (110.13461, 1.2782, None),  # 5
    (52.70986, 0.5478, (1.5676, 37.3)),
    (4.09419, 0.0, None),
    (0.0, 4.4737, None),  # 8: stop
    (4.24836, 1.5704, (1.5441, 56)),
    (-23.19294, 0.2684, None),  # 10
    (44.40735, 0.5935, (1.615, 25.9)),
    (4.54875, 0.1369, None),
    (4.39658, 1.0956, (1.5441, 56)),
    (26.9232, 3.8273, None),
    (-25.46722, 3.0859, (1.6714, 19.2)),  # 15
    (-10.58515, 0.6635, None),
    (-13.88713, 1.0264, (1.5441, 56)),
    (10.11645, 2.739, None),
    (0.0, 0.21, (1.5167, 64.1)),
    (0.0, 0.5025, None),  # 20
    (0.0, 0.1523, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-14.3321767, 3.005439e-03, -2.7632e-04, 6.4e-06, 1.18e-05, -4.12e-06, 7.45e-07, -7.97e-08, 4.74e-09, -1.19e-10),
    5: (-99.0, 4.3482e-03, -9.43303e-04, 8.8e-05, 4.02e-05, -2.25e-05, 5.36e-06, -7.1e-07, 5.06e-08, -1.51e-09),
    6: (0.000000000563, -8.290517e-03, -2.589257e-03, 2.459063e-03, -1.193136e-03, 3.87597e-04, -8.42e-05, 1.16e-05, -9.1e-07, 3.08e-08),
    7: (-0.138416859, -1.4289361e-02, -1.23491e-03, 2.229056e-03, -1.204289e-03, 4.11e-04, -9.22e-05, 1.31e-05, -1.06e-06, 3.69e-08),
    9: (0.036727938, -9.40377e-04, 5.15862e-04, -1.14877e-04, 1.29e-05, -3.74e-07, -1.16e-07, 3.73e-08, -4.67e-09, 1.92e-10),
    10: (4.953627573, -1.109523e-02, 1.5494601e-02, -9.030839e-03, 3.045986e-03, -6.53e-04, 9.18e-05, -8.29e-06, 4.36e-07, -1.01e-08),
    11: (-0.00000000255, -2.331988e-02, 3.181512e-02, -2.1042469e-02, 7.958392e-03, -1.879845e-03, 2.87419e-04, -2.81e-05, 1.61e-06, -4.12e-08),
    12: (0.302751929, -3.5869088e-02, 4.902351e-02, -3.5411008e-02, 1.5025024e-02, -3.947345e-03, 6.55409e-04, -6.71e-05, 3.84e-06, -9.26e-08),
    13: (0.205848959, -2.3277792e-02, 3.2942505e-02, -2.3246791e-02, 1.0233776e-02, -2.842888e-03, 5.00359e-04, -5.4e-05, 3.24e-06, -8.24e-08),
    14: (-0.00000000131, 3.266059e-03, 2.438829e-03, -1.619752e-03, 1.163309e-03, -4.8121e-04, 1.12805e-04, -1.44e-05, 8.65e-07, -1.67e-08),
    15: (-6.702870962, -1.22e-05, 5.28481e-04, -2.94e-05, -4.04e-05, 1.23e-05, -1.82e-06, 1.6e-07, -8.24e-09, 1.94e-10),
    16: (1.50733602, -9.150045e-03, 4.350287e-03, -9.88326e-04, 2.00062e-04, -4.77e-05, 8.02e-06, -7.05e-07, 2.67e-08, -2.41e-10),
    17: (0.00000000691, -3.5818955e-02, 1.3625031e-02, -3.817073e-03, 1.024193e-03, -2.65625e-04, 4.83e-05, -5.12e-06, 2.82e-07, -6.22e-09),
    18: (2.175309277, -2.4406914e-02, 9.582871e-03, -3.483849e-03, 1.040749e-03, -2.32601e-04, 3.53e-05, -3.34e-06, 1.77e-07, -4.02e-09),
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
# From surface 18, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[17:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
