"""US11480772B2/embodiment-1: miniature camera lens, 5 elements, 3.361 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.361 / 2.2
HALF_FIELD = 37.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.235, None),  # 1: stop
    (1.121, 0.639, (1.5444, 55.82)),
    (6.188, 0.041, None),
    (10.53, 0.234, (1.67, 19.39)),
    (3.611, 0.278, None),  # 5
    (-6.272, 0.312, (1.67, 19.39)),
    (-12.281, 0.222, None),
    (-8.385, 0.841, (1.5444, 55.82)),
    (-0.895, 0.158, None),
    (-1.205, 0.287, (1.5438, 56.03)),  # 10
    (2.05, 0.257, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.382, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.054895, -2.4131e-02, 2.3154e-01, -1.4763e+00, 4.5048e+00, -7.7621e+00, 7.4107e+00, -6.2199e+00, 6.8153e+00, -4.1777e+00),
    3: (-229.26, -8.1156e-02, -6.8739e-01, 4.7997e+00, -1.6172e+01, 3.2412e+01, -3.8834e+01, 2.4464e+01, -1.5034e+01, 1.5209e+01),
    4: (134.28, -1.88e-01, 4.2517e-01, 2.3312e-01, -3.5965e-01, 1.1613e-01, -5.0213e+00, 8.9422e+00, -3.0259e+00, 7.7097e-01),
    5: (26.598, -1.8148e-01, 2.5884e+00, -2.0733e+01, 1.0985e+02, -3.4558e+02, 5.8917e+02, -3.8291e+02, -1.9761e+02, 2.3769e+02),
    6: (2.0724, -3.9011e-01, 1.2842e+00, -1.1276e+01, 5.9154e+01, -1.8351e+02, 3.1061e+02, -2.2371e+02, 3.4636e+00, -2.3343e+01),
    7: (-387.9, -2.9301e-01, 5.4684e-02, 8.8145e-01, -3.7245e+00, 8.8142e+00, -9.6125e+00, 3.6831e+00, 2.7782e-01, -1.874e-01),
    8: (-0.058292, -2.1473e-01, 1.77e-01, -4.5188e-01, 7.5999e-01, -4.8626e-01, 1.3273e-01, -3.1347e-02, -2.7392e-03, 7.351e-03),
    9: (-1.021, 4.2533e-01, -5.8088e-01, 6.7327e-01, -4.9221e-01, 2.0885e-01, -4.7193e-02, 4.657e-03, -1.5429e-04, 2.0386e-05),
    10: (-5.5559, -7.2325e-02, 7.0158e-02, -2.2126e-02, 4.0933e-03, -9.8266e-04, 2.6798e-04, -3.1748e-05, -8.0294e-07, 3.026e-07),
    11: (-23.202, -1.0975e-01, 8.5442e-02, -5.511e-02, 2.1112e-02, -4.7886e-03, 6.3973e-04, -4.4784e-05, 4.2975e-07, 1.3172e-07),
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
