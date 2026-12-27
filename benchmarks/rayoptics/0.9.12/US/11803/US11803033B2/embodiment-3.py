"""US11803033B2/embodiment-3: wide-angle lens, 5 elements, 2.1 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 2.1 / 2.25
HALF_FIELD = 59.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.942, None),  # 1: stop
    (-3.462, 0.32, (1.5444, 55.82)),
    (-9.13, 0.623, None),
    (5.588, 0.758, (1.5444, 55.82)),
    (-1.644, 0.152, None),  # 5
    (10.041, 0.23, (1.661, 20.53)),
    (5.473, 0.195, None),
    (-1.869, 1.08, (1.5444, 55.82)),
    (-0.925, 0.129, None),
    (1.262, 0.471, (1.67, 19.39)),  # 10
    (0.672, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-9.7293, 2.9887e-01, -1.6588e-01, -1.3831e-01, 5.7081e-01, -7.4087e-01, 5.3151e-01, -2.2409e-01, 5.3163e-02, -5.7312e-03),
    3: (-14.718, 5.4245e-01, -1.8175e+00, 1.2986e+01, -5.9768e+01, 1.6613e+02, -2.7805e+02, 2.738e+02, -1.4513e+02, 3.1711e+01),
    4: (2.0671, 5.6599e-01, -1.3779e+01, 1.8523e+02, -1.5211e+03, 7.8567e+03, -2.5609e+04, 5.0934e+04, -5.6272e+04, 2.6449e+04),
    5: (-7.0325, 1.9033e-02, -5.7993e+00, 5.0865e+01, -2.5308e+02, 7.866e+02, -1.5563e+03, 1.9041e+03, -1.3162e+03, 3.9401e+02),
    6: (-3.7578, 1.7544e-01, -4.5434e+00, 2.1523e+01, -6.0209e+01, 1.0869e+02, -1.3058e+02, 1.025e+02, -4.8323e+01, 1.0494e+01),
    7: (5.7182, 5.349e-01, -4.1183e+00, 1.3598e+01, -2.7755e+01, 3.7131e+01, -3.2533e+01, 1.7877e+01, -5.5539e+00, 7.4039e-01),
    8: (-4.7017, 4.8558e-01, -1.3106e+00, 1.4592e+00, 1.7542e-01, -1.9126e+00, 1.9212e+00, -9.5011e-01, 2.5802e-01, -3.2105e-02),
    9: (-2.484, -3.8261e-01, 1.468e+00, -4.0506e+00, 6.9109e+00, -7.5145e+00, 5.1798e+00, -2.1623e+00, 4.9458e-01, -4.7346e-02),
    10: (-14.533, -4.4619e-02, -1.3724e-01, 1.2421e-01, -6.1887e-02, 1.7949e-02, -3.0986e-03, 4.5359e-04, -6.2921e-05, 3.8283e-06),
    11: (-4.0219, -1.2965e-01, 7.9056e-02, -5.1282e-02, 2.743e-02, -1.0339e-02, 2.5284e-03, -3.7879e-04, 3.139e-05, -1.0923e-06),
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
