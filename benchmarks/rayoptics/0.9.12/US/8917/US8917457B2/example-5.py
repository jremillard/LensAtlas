"""US8917457B2/example-5: miniature camera lens, 5 elements, 4.674 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3  # not given in the patent
EPD = 4.674 / 2
HALF_FIELD = 37.635

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.227, 0.506, (1.5447, 56.15)),  # 1
    (-17.428, 0.011, None),
    (0.0, 0.081, None),  # 3: stop
    (2.09, 0.174, (1.632, 23.41)),
    (1.313, 0.627, None),  # 5
    (-50.187, 1.689, (1.51731, 66.05)),
    (-2.094, 0.1, None),
    (-1.529, 0.77, (1.5447, 56.15)),
    (-1.278, 0.167, None),
    (10.344, 0.927, (1.5447, 56.15)),  # 10
    (1.329, 1.161, None),
    (0.0, 0.145, (1.51633, 64.14)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.7212, 1.2075e-03, -1.5473e-03, 7.3045e-04, -7.7458e-04, 1.0129e-03, -1.2289e-04),
    2: (-50.0, 1.1692e-02, 4.2697e-02, -6.6919e-02, 4.9147e-02, -1.7333e-02, 2.2953e-03),
    4: (-17.665, -1.068e-02, 2.8697e-02, -1.5939e-02, -6.0467e-03, 8.2962e-03, -2.8954e-03),
    5: (-6.2748, 4.1661e-02, -8.3601e-03, 2.9103e-02, -3.0547e-02, 1.407e-02, -2.2202e-03),
    6: (-50.0, -2.8994e-02, 9.8911e-03, -2.2193e-02, 2.4856e-02, -1.6524e-02, 4.311e-03),
    7: (-0.061896, 6.1453e-03, 7.5631e-03, -1.2454e-02, 7.0315e-03, -2.0549e-03, 2.59e-04),
    8: (-2.3013, 2.3444e-02, -1.4759e-02, 5.5224e-03, -1.272e-03, 3.7309e-04, -4.7435e-05),
    9: (-3.5773, -2.2167e-02, 9.3315e-03, -1.7718e-03, 5.5149e-04, -1.4996e-05, -7.829e-06),
    10: (-79.56, -5.685e-02, 5.6706e-03, 6.9664e-04, -1.4444e-04, 1.676e-05, -1.2275e-06),
    11: (-5.9437, -2.8016e-02, 5.3621e-03, -8.949e-04, 9.628e-05, -5.9087e-06, 1.5574e-07),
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
