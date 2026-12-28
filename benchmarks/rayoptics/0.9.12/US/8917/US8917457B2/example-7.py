"""US8917457B2/example-7: miniature camera lens, 5 elements, 4.674 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 4.674 / 2.4
HALF_FIELD = 37.821

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.802, 0.494, (1.5447, 56.15)),  # 1
    (-33.921, 0.026, None),
    (0.0, 0.104, None),  # 3: stop
    (4.056, 0.174, (1.632, 23.41)),
    (1.772, 0.535, None),  # 5
    (-13.817, 1.474, (1.5447, 56.15)),
    (-1.973, 0.138, None),
    (-1.109, 0.57, (1.5447, 56.15)),
    (-1.142, 1.088, None),
    (-4.925, 0.101, (1.5447, 56.15)),  # 10
    (2.676, 0.85, None),
    (0.0, 0.145, (1.51633, 64.14)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.4494, -2.0675e-02, 3.4502e-03, -3.7039e-02, 3.0031e-02, -8.9832e-03, -6.0167e-03),
    2: (38.806, 4.783e-02, -2.0202e-02, -1.5612e-02, 7.4281e-02, -7.6583e-02, 3.0094e-02),
    4: (8.0054, -7.2189e-02, 5.1454e-02, -4.3572e-02, -3.7166e-03, 2.4544e-02, -1.8277e-02),
    5: (-4.2233, 6.335e-03, 6.1293e-02, -1.7995e-02, -2.3268e-02, 3.2905e-02, -9.0891e-03),
    6: (20.158, -2.7167e-02, -1.0473e-02, 1.0361e-02, -1.2915e-02, 4.8233e-03, -1.6976e-04),
    7: (-0.57989, 7.3106e-03, -6.4602e-03, -1.9538e-03, 2.4382e-03, -1.5009e-03, 3.299e-04),
    8: (-0.66883, 8.6117e-02, 1.4279e-02, -1.9085e-03, -7.2561e-04, 3.3724e-04, 2.1047e-05),
    9: (-2.0466, -1.1752e-02, 1.8208e-02, -1.6848e-03, 2.0672e-04, -1.1326e-04, 1.287e-05),
    10: (-45.862, -4.7751e-02, 3.7485e-03, 6.3223e-04, -3.7113e-05, -7.6642e-06, 5.7451e-07),
    11: (-13.092, -3.7318e-02, 6.357e-03, -1.1595e-03, 1.5802e-04, -1.242e-05, 4.2058e-07),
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
