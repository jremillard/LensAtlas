"""US9535235B2/example-1: miniature camera lens, 5 elements, 3.04 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 3.04 / 2.3
HALF_FIELD = 37.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.155, None),  # 1: stop
    (1.388, 0.449, (1.544, 55.57)),
    (-8.46, 0.056, None),
    (-56.627, 0.19, (1.635, 23.97)),
    (2.725, 0.253, None),  # 5
    (0.0, 0.252, (1.535, 56.16)),
    (0.0, 0.38, None),
    (-2.016, 0.442, (1.544, 55.57)),
    (-0.631, 0.048, None),
    (2.336, 0.242, (1.535, 56.16)),  # 10
    (0.735, 0.325, None),
    (-3.248, 0.195, (1.535, 56.16)),
    (9.95, 0.15, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.539, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.3857, -4.944e-02, 4.052e-02, -5.292e-01, 5.449e-01, 9.296e-01, -2.958e+00),
    3: (0.0, -3.279e-01, 2.024e+00, -7.987e+00, 1.797e+01, -2.561e+01, 1.557e+01),
    4: (0.0, -5.177e-01, 3.585e+00, -1.215e+01, 2.447e+01, -3.265e+01, 2.091e+01),
    5: (-30.85, -1.417e-01, 1.58e+00, -4.142e+00, 6.154e+00, -6.943e+00, 4.411e+00),
    6: (0.0, -3.976e-01, 4.556e-01, -4.49e-01, 1.201e+00, -8.413e-01, 0.0),
    7: (0.0, -2.019e-01, 1.289e-01, -2.38e-01, 4.938e-01, 0.0, 0.0),
    8: (0.0, 1.042e-01, -3.501e-03, -2.671e-02, -1.099e-01, 9.101e-02, 0.0),
    9: (-4.361, -2.426e-01, 3.38e-01, -1.661e-01, 9.53e-02, -6.183e-02, 1.46e-02),
    10: (0.0, -2.952e-01, 6.848e-02, 1.828e-02, -1.382e-02, 2.829e-03, -1.955e-04),
    11: (-8.87, -1.978e-01, 9.697e-02, -4.198e-02, 1.385e-02, -2.88e-03, 2.569e-04),
    12: (0.0, 5.181e-02, -1.765e-03, -3.292e-04, -7.781e-05, 0.0, 0.0),
    13: (0.0, -2.83e-02, 5.885e-03, 3.45e-04, -2.434e-04, 0.0, 0.0),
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
