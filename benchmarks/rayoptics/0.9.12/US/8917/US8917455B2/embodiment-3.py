"""US8917455B2/embodiment-3: miniature camera lens, 6 elements, 4.156 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.156 / 3.2
HALF_FIELD = 38.568

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-51.6608, 0.55, (1.53071, 55.67)),  # 1
    (3.8768, 3.202, None),
    (4.5535, 0.7634, (1.63493, 23.89)),
    (8.1682, 3.82, None),
    (0.0, 0.0, None),  # 5: stop
    (2.2847, 1.211, (1.53071, 55.67)),
    (-4.8589, 0.2, None),
    (27.5864, 0.5, (1.63493, 23.89)),
    (1.9602, 0.5251, None),
    (1.9235, 0.71, (1.53071, 55.67)),  # 10
    (1.9019, 0.909, None),
    (13.5849, 1.5632, (1.63493, 23.89)),
    (-23.9264, 1.2468, None),
    (0.0, 0.4, (1.51633, 64.14)),
    (0.0, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (5.0, -2.36892e-03, 2.28612e-04, -5.01395e-06),
    2: (-5.0, 6.35893e-03, -6.43852e-04, 6.13916e-05),
    3: (-4.992, 2.91448e-03, -7.05027e-04, 8.6567e-05),
    4: (-1.084, -3.57126e-03, -4.87021e-05, 6.46356e-05),
    6: (-1.312, 5.44552e-03, 3.11419e-03, -8.98067e-04),
    7: (-4.146, 2.83431e-02, -1.0009e-02, 6.33877e-04),
    8: (0.0, 2.55526e-02, -8.57471e-03, 0.0),
    9: (-3.832, 3.21058e-02, 7.16734e-03, 7.08642e-04),
    10: (-3.755, -1.67129e-02, -5.64958e-03, 3.2829e-03),
    11: (-1.122, -4.68131e-02, 2.86083e-03, 8.24444e-04),
    12: (0.756, -3.58875e-03, 7.72697e-04, -1.41169e-05),
    13: (-5.0, -5.333e-03, 7.14335e-04, 2.85829e-05),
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
