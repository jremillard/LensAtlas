"""US8917457B2/example-11: miniature camera lens, 4 elements, 4.096 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.096 / 2.4
HALF_FIELD = 35.877

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.061, None),  # 1: stop
    (1.783, 0.497, (1.53048, 55.72)),
    (-705.728, 0.05, None),
    (2.173, 0.204, (1.632, 23.41)),
    (1.29, 1.041, None),  # 5
    (32.794, 0.673, (1.5447, 56.15)),
    (-2.897, 0.823, None),
    (2.117, 0.493, (1.53048, 55.72)),
    (1.044, 0.575, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.193, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.42324, 6.9914e-03, -1.169e-02, 1.0573e-02, 1.3862e-02, 4.185e-03, -2.3573e-03, 0.0),
    3: (50.0, 3.7893e-02, -6.1868e-02, 9.052e-02, -1.7986e-05, 1.435e-02, -1.8891e-02, 0.0),
    4: (-5.9167, -5.7113e-02, -4.6979e-02, 9.4007e-02, 7.3076e-03, -1.471e-02, -1.9858e-02, 0.0),
    5: (-2.9203, -1.003e-02, 2.3572e-02, -1.8571e-02, 6.2285e-02, -2.7352e-02, -4.9821e-03, 0.0),
    6: (-50.0, 8.995e-03, -1.502e-02, 1.3386e-02, -3.7576e-03, 4.886e-04, -1.4986e-05, 0.0),
    7: (-8.2384, -6.8031e-02, 4.8191e-02, -3.4181e-02, 1.7251e-02, -3.3265e-03, 2.0354e-05, 4.6061e-05),
    8: (-17.814, -1.8346e-01, 3.9447e-02, -2.3698e-03, 2.004e-04, -1.4068e-04, 1.408e-05, 0.0),
    9: (-4.9876, -8.7994e-02, 2.904e-02, -8.1125e-03, 1.4869e-03, -1.4905e-04, 5.9674e-06, 0.0),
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
