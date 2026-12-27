"""US8917455B2/embodiment-2: miniature camera lens, 7 elements, 3.754 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.754 / 3.2
HALF_FIELD = 41.3455

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.1191, 0.55, (1.85135, 40.1)),  # 1
    (2.533, 0.5132, None),
    (3.1051, 0.8424, (1.82114, 24.06)),
    (5.5712, 3.931, None),
    (2.0868, 1.072, (1.59201, 67.02)),  # 5
    (-181.2845, 0.2, None),
    (0.0, 0.0, None),  # 7: stop
    (5.2934, 0.6793, (1.85135, 40.1)),
    (-9.4008, 0.4687, (1.82114, 24.06)),
    (4.3096, 0.964, None),  # 10
    (-4.5361, 0.4, (1.77377, 47.17)),
    (-4863.2721, 1.581, None),
    (-15.0779, 0.896, (1.82114, 24.06)),
    (-4.9623, 0.2027, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 15
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (9.975, 5.45942e-03, -1.17913e-03, 6.14112e-05),
    2: (0.028, -5.9245e-03, 3.5436e-03, -7.18809e-04),
    3: (-4.944, -2.93256e-03, 2.56724e-03, -1.5262e-04),
    4: (-16.419, -5.87501e-03, 9.32666e-04, 4.10944e-05),
    5: (-0.869, 3.97321e-03, 4.4662e-04, 3.23707e-04),
    6: (-9645.985, -2.36383e-02, 1.14055e-02, -2.04346e-03),
    8: (-2.017, -1.25319e-02, 1.0483e-02, -2.75134e-03),
    10: (-37.283, 8.97816e-02, -2.64567e-02, 2.13844e-02),
    11: (-3.217, 3.81585e-03, -1.49213e-02, 1.03508e-03),
    12: (-14369395.106, 1.4317e-02, -1.10677e-02, 1.12467e-03),
    13: (-1.99, 5.0005e-03, -1.15848e-03, 9.16097e-05),
    14: (-2.578, 1.1615e-02, -2.73641e-03, 1.80048e-04),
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
