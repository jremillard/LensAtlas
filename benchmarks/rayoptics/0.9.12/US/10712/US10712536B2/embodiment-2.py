"""US10712536B2/embodiment-2: miniature camera lens, 6 elements, 4.136 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.136 / 2.2
HALF_FIELD = 43.485

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.985, 0.471, (1.5449, 55.93)),
    (7.935, 0.034, None),
    (3.471, 0.215, (1.9229, 18.9)),
    (2.988, 0.348, None),  # 5
    (-4.328, 0.21, (1.859, 22.73)),
    (-13.724, 0.086, None),
    (5.833, 0.448, (1.5352, 56.09)),
    (-22.044, 0.725, None),
    (20.28, 0.755, (1.5352, 56.09)),  # 10
    (-1.711, 0.771, None),
    (-1.654, 0.25, (1.5352, 56.09)),
    (4.233, 0.225, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.3325, 6.1786e-03, 1.4806e-03, -1.5866e-02, 1.4609e-02, 2.6154e-03, -8.7296e-03, 6.5658e-04),
    3: (-129.13, -1.1244e-02, -9.5129e-03, 2.0387e-02, 8.4548e-03, -5.6433e-03, -1.6173e-02, 1.2614e-03),
    4: (-10.302, -3.7323e-02, -1.1619e-02, 2.6308e-02, 1.5086e-02, -6.2048e-03, -1.0265e-02, -7.6181e-04),
    5: (-0.29416, -4.9179e-02, -3.0214e-02, 1.4246e-02, 1.4333e-02, -1.3021e-03, -7.9758e-03, 5.1178e-03),
    6: (13.375, 2.8242e-03, 1.865e-03, -4.9538e-03, 6.8489e-04, -1.1235e-03, 1.6999e-03, 1.2792e-02),
    7: (100.42, -3.2864e-02, 5.3683e-02, 1.4091e-02, -1.3872e-02, -2.0241e-04, -2.2223e-04, 1.7241e-03),
    8: (-55.478, -9.9273e-02, 4.5629e-02, 4.2962e-04, -9.5219e-04, -1.7541e-04, -3.6066e-04, -1.9681e-05),
    9: (172.61, -6.4268e-02, -8.0098e-04, -6.057e-03, 4.1363e-03, 1.0362e-04, -1.0306e-04, 2.2232e-04),
    10: (29.751, -3.5073e-02, 1.1988e-02, -3.2524e-03, -5.0886e-05, 6.6466e-05, 1.9617e-05, -3.4687e-06),
    11: (-0.62572, 2.475e-02, 5.7712e-03, -6.4376e-04, 2.4393e-04, -3.5344e-05, -6.1547e-06, 1.114e-06),
    12: (-3.1433, -2.4406e-02, 5.9307e-03, 1.504e-04, -6.8051e-05, -5.9336e-06, 1.5365e-06, -7.3955e-08),
    13: (0.45848, -3.4132e-02, 3.2767e-03, -1.6411e-04, 8.787e-06, -5.9689e-06, 8.2829e-07, -3.3622e-08),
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
