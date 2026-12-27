"""US9880372B2/example-5: wide-angle lens, 5 elements, 3.05 mm, f/2.44. RayOptics 0.9.12.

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
EPD = 3.05 / 2.44
HALF_FIELD = 45.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.017, None),  # 1: stop
    (2.474, 0.533, (1.535, 56.16)),
    (-3.138, 0.238, None),
    (-1.794, 0.244, (1.614, 25.58)),
    (-11.347, 0.082, None),  # 5
    (10.434, 0.299, (1.544, 55.57)),
    (-13.62, 0.183, None),
    (-2.773, 0.435, (1.544, 55.57)),
    (-0.995, 0.421, None),
    (3.276, 0.455, (1.535, 56.16)),  # 10
    (0.922, 0.37, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.109e-01, -1.393e-01, 1.383e-02, -6.947e-01, 2.516e-01, 0.0, 0.0),
    3: (0.0, -2.716e-01, -9.857e-02, 1.198e-01, -1.389e-01, 2.724e-01, -5.679e-01, 0.0),
    4: (0.0, -2.814e-01, 4.345e-01, 9.541e-02, -8.646e-02, -2.537e-01, 1.48e-01, 0.0),
    5: (0.0, -1.427e-01, 2.745e-01, 2.053e-02, -2.779e-01, 1.532e-01, -3.808e-02, 0.0),
    6: (0.0, -1.275e-01, -3.301e-02, 2.281e-01, -1.818e-01, 5.137e-02, -1.413e-02, 0.0),
    7: (0.0, -1.297e-01, 4.059e-02, 1.561e-02, 5.678e-03, -7.109e-04, 3.141e-03, 0.0),
    8: (0.0, 2.882e-02, 1.436e-02, 5.927e-04, 2.628e-03, 5.265e-04, -2.717e-03, 0.0),
    9: (-0.8525, 2.302e-01, -1.341e-01, 1.206e-01, -5.324e-02, 1.427e-02, 3.938e-03, -3.148e-03),
    10: (0.0, -1.68e-01, 4.289e-02, -2.504e-02, 1.249e-02, -3.042e-03, 4.838e-04, -4.713e-05),
    11: (-4.018, -9.001e-02, 3.44e-02, -1.217e-02, 3.018e-03, -5.148e-04, 5.112e-05, -2.124e-06),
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
