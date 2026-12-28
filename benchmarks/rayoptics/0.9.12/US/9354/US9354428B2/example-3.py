"""US9354428B2/example-3: miniature camera lens, 6 elements, 2.94 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 2.94 / 2.4
HALF_FIELD = 37.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.082, None),  # 1: stop
    (1.5581, 0.418, (1.544, 55.57)),
    (-5.9647, 0.049, None),
    (-11.2988, 0.2, (1.614, 25.58)),
    (-50.0, 0.102, None),  # 5
    (-3.4765, 0.2, (1.614, 25.58)),
    (6.8837, 0.165, None),
    (3.58, 0.328, (1.544, 55.57)),
    (-6.9444, 0.325, None),
    (-1.3072, 0.333, (1.544, 55.57)),  # 10
    (-0.6125, 0.057, None),
    (12.2624, 0.416, (1.535, 56.16)),
    (0.6558, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.541, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-11.86, 3.142e-01, -9.216e-01, 1.681e+00, -3.205e+00, 1.394e+00, -6.872e-01),
    3: (0.0, -1.988e-01, -1.638e-01, -9.117e-01, 3.849e+00, -9.085e+00, 7.637e+00),
    4: (0.0, -9.778e-02, -1.167e-01, 1.251e+00, -9.532e+00, 2.101e+01, -1.454e+01),
    5: (0.0, -5.475e-02, -1.369e-01, 5.169e-01, -4.019e+00, 7.01e+00, -3.518e+00),
    6: (-73.47, -2.938e-01, 1.525e-01, 1.995e+00, -4.73e+00, 3.588e+00, 0.0),
    7: (67.95, -1.197e-01, 3.076e-02, 7.324e-01, -6.269e-01, 3.281e-02, 0.0),
    8: (10.73, -1.825e-01, 1.625e-01, -1.066e+00, 2.551e+00, -2.834e+00, 1.195e+00),
    9: (22.88, -1.005e-01, 3.445e-03, 2.671e-02, 5.356e-02, 0.0, 0.0),
    10: (0.4859, 6.456e-02, 1.066e-01, 3.521e-02, 3.895e-02, 0.0, 0.0),
    11: (-3.855, -1.981e-01, 5.184e-01, -7.372e-01, 6.362e-01, -2.236e-01, 1.019e-02),
    12: (0.0, -9.632e-02, -1.085e-01, 4.16e-02, 7.583e-03, 9.526e-03, -5.265e-03),
    13: (-6.579, -1.318e-01, 6.941e-02, -4.066e-02, 1.521e-02, -3.155e-03, 2.675e-04),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
