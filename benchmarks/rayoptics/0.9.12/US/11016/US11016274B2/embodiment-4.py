"""US11016274B2/embodiment-4: wide-angle lens, 13 elements, 17.16 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 17.16 / 1.83
HALF_FIELD = 51.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1163.304, 2.32, (1.51633, 64.1)),  # 1
    (22.678, 16.36, None),
    (55.976, 1.88, (1.9027, 31)),
    (23.969, 9.17, None),
    (-44.927, 1.55, (1.59522, 67.7)),  # 5
    (51.189, 7.17, (1.816, 46.6)),
    (-123.517, 0.5, None),
    (49.737, 5.76, (1.9027, 31)),
    (-104.809, 2.32, None),
    (212.838, 4.41, (1.883, 40.8)),  # 10
    (-46.62, 1.5, (1.51742, 52.4)),
    (19.625, 4.37, None),
    (-76.613, 1.3, (1.54072, 47.2)),
    (76.613, 0.2, None),
    (22.844, 7.56, (1.497, 81.5)),  # 15
    (-39.053, 1.29, None),
    (0.0, 2.21, None),  # 17: stop
    (-64.938, 6.31, (1.497, 81.5)),
    (-14.794, 1.28, (1.8919, 37.1)),
    (-785.602, 0.19, None),  # 20
    (42.469, 8.69, (1.497, 81.5)),
    (-22.898, 0.2, None),
    (3778.661, 3.46, (1.51633, 64.1)),
    (-41.203, 40.51, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 5.64574e-04, 1.97328e-05, -2.35252e-06, 4.23575e-09, 5.42797e-09, -2.10611e-10, 4.20339e-12, -1.01582e-13, 1.62898e-15, -9.70339e-18, 1.00686e-18, 3.42335e-20, -3.47088e-21, 5.55518e-23),
    2: (0.0, 7.78641e-04, -4.38226e-05, 7.34157e-06, -8.91755e-07, 5.25007e-08, -9.57961e-10, -7.63818e-11, 1.83223e-12, 4.04236e-13, -2.92323e-14, 9.641e-16, -3.7766e-17, 1.44261e-18, -2.15386e-20),
    4: (-0.478402, 0.0, 2.00401e-05, 0.0, 7.4782e-08, 0.0, -2.72167e-10, 0.0, 3.92382e-12, 0.0, -8.64942e-15, 0.0, 0.0, 0.0, 0.0),
    8: (-3.08804, 1.06578e-04, -5.05584e-05, 1.43808e-05, -2.13437e-06, 1.13428e-07, 1.17144e-08, -2.08685e-09, 7.39486e-11, 7.53361e-12, -1.01833e-12, 6.77213e-14, -3.62864e-15, 1.39215e-16, -2.43159e-18),
    23: (-183227000.0, 0.0, -2.13547e-05, 0.0, 2.95168e-08, 0.0, -1.61687e-09, 0.0, 2.36512e-11, 0.0, -2.00959e-13, 0.0, 8.81487e-16, 0.0, -1.57627e-18),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
