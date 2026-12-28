"""US9042035B2/embodiment-8: miniature camera lens, 5 elements, 7.502 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.502 / 1.88
HALF_FIELD = 33.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.033, 1.47, (1.53113, 55.75)),  # 1
    (-20.091, 0.0, None),
    (0.0, 0.47, None),  # 3: stop
    (-5.764, 0.6, (1.65055, 21.53)),
    (-600.0, 0.574, None),  # 5
    (3.949, 0.89, (1.53113, 55.75)),
    (10.172, 0.834, None),
    (-4.247, 1.28, (1.53113, 55.75)),
    (-1.791, 0.576, None),
    (-11755.0, 0.7, (1.53113, 55.75)),  # 10
    (1.927, 0.604, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.814e-03, -6.805e-04, 1.399e-04, -6.015e-05, 0.0),
    2: (0.0, -2.928e-03, -6.194e-04, -4.257e-04, 4.884e-05, 0.0),
    4: (0.0, 7.982e-03, -6.497e-04, -5.815e-04, 1.134e-04, 0.0),
    5: (0.0, -3.242e-03, 1.933e-03, -5.643e-04, 5.448e-05, 0.0),
    6: (0.0, -1.864e-02, 4.787e-04, -1.642e-04, -1.401e-05, 0.0),
    7: (0.0, 2.786e-04, -2.883e-03, 2.854e-04, -3.719e-05, 0.0),
    8: (0.0, 1.222e-02, -1.449e-03, -1.396e-04, -1.283e-06, 0.0),
    9: (-3.817, -1.194e-02, 3.362e-03, -7.116e-04, 4.989e-05, 0.0),
    10: (-0.000000005674, -2.367e-02, 2.369e-03, -3.634e-04, 2.046e-05, 0.0),
    11: (-6.846, -1.38e-02, 1.253e-03, -1.115e-04, 5.128e-06, -9.891e-08),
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
