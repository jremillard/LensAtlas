"""US9880372B2/example-4: miniature camera lens, 5 elements, 3.08 mm, f/2.46. RayOptics 0.9.12.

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
EPD = 3.08 / 2.46
HALF_FIELD = 44.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.012, None),  # 1: stop
    (2.518, 0.543, (1.535, 56.16)),
    (-2.928, 0.242, None),
    (-1.868, 0.22, (1.614, 25.58)),
    (-14.988, 0.094, None),  # 5
    (13.008, 0.321, (1.544, 55.57)),
    (-11.467, 0.181, None),
    (-2.686, 0.425, (1.544, 55.57)),
    (-0.996, 0.344, None),
    (3.579, 0.545, (1.544, 55.57)),  # 10
    (0.944, 0.34, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.653, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.174e-01, -1.451e-01, 2.008e-02, -6.69e-01, 2.332e-01, 0.0, 0.0),
    3: (0.0, -2.682e-01, -7.935e-02, 1.12e-01, -1.873e-01, 2.624e-01, -3.913e-01, 0.0),
    4: (0.0, -2.764e-01, 4.359e-01, 1.014e-01, -7.993e-02, -2.473e-01, 1.552e-01, 0.0),
    5: (0.0, -1.43e-01, 2.807e-01, 2.606e-02, -2.738e-01, 1.553e-01, -3.702e-02, 0.0),
    6: (0.0, -1.208e-01, -2.874e-02, 2.327e-01, -1.798e-01, 5.165e-02, -1.377e-02, 0.0),
    7: (0.0, -1.3e-01, 4.789e-02, 1.578e-02, 4.886e-03, -1.001e-03, 3.494e-03, 0.0),
    8: (0.0, 2.855e-02, 1.061e-02, 3.917e-04, 3.654e-03, 1.26e-03, -2.751e-03, 0.0),
    9: (-0.8359, 2.259e-01, -1.32e-01, 1.212e-01, -5.318e-02, 1.426e-02, 4.007e-03, -3.018e-03),
    10: (0.0, -1.681e-01, 4.44e-02, -2.493e-02, 1.254e-02, -3.007e-03, 4.904e-04, -5.294e-05),
    11: (-4.449, -8.413e-02, 3.294e-02, -1.204e-02, 3.033e-03, -5.141e-04, 5.107e-05, -2.176e-06),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
