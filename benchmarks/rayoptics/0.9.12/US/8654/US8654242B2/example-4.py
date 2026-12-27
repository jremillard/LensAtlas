"""US8654242B2/example-4: miniature camera lens, 5 elements, 3.781 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 3.781 / 2.88
HALF_FIELD = 37.482

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.203, 0.55, (1.5447, 56.15)),
    (-6.447, 0.05, None),
    (3.388, 0.3, (1.632, 23.41)),
    (1.497, 0.649, None),  # 5
    (-231.634, 0.728, (1.5447, 56.15)),
    (-2.374, 0.469, None),
    (-3.121, 0.483, (1.5447, 56.15)),
    (-1.167, 0.229, None),
    (-4.421, 0.4, (1.5447, 56.15)),  # 10
    (1.266, 0.519, None),
    (0.0, 0.145, (1.51633, 64.14)),
    (0.0, 0.305, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.069639, 8.2743e-04, -1.9487e-02, 2.3559e-02, -4.9826e-03, 2.4339e-03, -8.3051e-03),
    3: (22.537, 2.69e-02, 8.7462e-03, 1.371e-02, 1.9079e-02, -1.4961e-02, 3.0707e-03),
    4: (-16.249, -8.668e-02, 8.5639e-02, -3.0127e-02, 8.3691e-03, 1.1855e-02, -4.9716e-03),
    5: (-4.9556, -4.1426e-03, 3.2237e-02, -2.673e-02, 2.1868e-02, -9.3368e-03, 3.5305e-03),
    6: (-30.0, -7.0365e-03, 1.8045e-03, 1.5331e-02, -2.4917e-03, -1.3829e-03, 4.6565e-04),
    7: (-2.0568, -2.564e-02, -4.7811e-03, 4.1108e-03, 4.3661e-03, 1.0528e-04, -1.7014e-04),
    8: (2.6216, 2.0248e-02, 1.5794e-02, -5.4001e-03, -4.2137e-03, 3.3777e-03, -8.526e-04),
    9: (-4.8364, -1.6483e-02, 3.7793e-02, -1.1137e-02, 4.8893e-04, -7.5359e-05, 4.5712e-05),
    10: (-4.3417, -6.8871e-02, 2.2296e-02, -6.0629e-04, -7.4334e-04, 1.5202e-04, -9.9989e-06),
    11: (-8.6535, -6.1579e-02, 1.837e-02, -4.0568e-03, 3.625e-04, -8.8422e-06, 1.5622e-07),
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
