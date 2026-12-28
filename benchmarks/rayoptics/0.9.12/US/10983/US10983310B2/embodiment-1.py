"""US10983310B2/embodiment-1: miniature camera lens, 6 elements, 3.614 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.614 / 2.2
HALF_FIELD = 39.185

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.844, 0.215, (1.671, 19.243)),
    (1.33, 0.036, None),
    (1.415, 0.513, (1.545, 55.987)),
    (6.93, 0.134, None),  # 5
    (1.936, 0.23, (1.618, 63.334)),
    (2.295, 0.354, None),
    (-4.498, 0.369, (1.535, 56.093)),
    (-2.302, 0.373, None),
    (-0.87, 0.28, (1.661, 20.373)),  # 10
    (-1.16, 0.035, None),
    (1.747, 1.038, (1.535, 56.093)),
    (1.39, 0.813, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.73106, -1.098e-01, 5.7735e-02, -6.971e-02, -2.4051e-02, 3.9613e-02, 1.1197e-01, -1.1714e-01),
    3: (-2.9746, -1.4451e-01, 2.009e-01, -6.4776e-02, -3.3156e-01, 1.6076e-01, 5.9607e-01, -5.1108e-01),
    4: (0.97907, -2.4568e-01, 2.4908e-01, -2.4215e-01, -1.373e-01, 1.6438e-01, 1.7159e-01, -2.3491e-01),
    5: (-350.0, -1.0505e-01, -5.5941e-03, 2.6109e-02, 2.3566e-02, -6.7791e-02, -1.0416e-01, 1.6366e-01),
    6: (-3.9076, -1.9126e-01, 1.6579e-02, -4.9193e-02, 2.0213e-02, 5.9896e-03, -8.6034e-02, 1.5068e-01),
    7: (-0.6463, -8.8872e-02, -1.0019e-01, 4.5411e-02, 9.2343e-02, -7.7174e-02, -1.3967e-01, 1.2956e-01),
    8: (0.0, -1.5467e-01, 3.4399e-02, -2.265e-03, -5.2784e-03, 4.3272e-02, 3.9704e-02, -1.0927e-01),
    9: (2.878, -1.2996e-01, 4.1631e-02, 3.4744e-02, -1.1891e-03, 1.0324e-02, 5.7704e-03, 3.6088e-03),
    10: (-4.7541, -8.6503e-02, -8.5158e-03, -1.1981e-02, 5.2083e-03, 7.5506e-04, -2.7467e-03, -7.0973e-04),
    11: (-4.0121, 1.0822e-03, -2.8851e-02, 2.3119e-03, 2.6486e-03, 1.0969e-03, 4.1585e-04, -2.3251e-04),
    12: (-13.913, -1.0374e-01, 1.8196e-02, 1.6304e-04, -1.0335e-04, -1.449e-05, -8.435e-06, 2.1082e-06),
    13: (-6.2215, -4.3191e-02, 8.7653e-03, -1.4059e-03, 7.5331e-05, -4.7387e-07, 1.0546e-07, -2.8931e-08),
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
