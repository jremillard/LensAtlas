"""US9671587B2/example-2: miniature camera lens, 4 elements, 4.12 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.12 / 1.9
HALF_FIELD = 35.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.387, None),  # 1: stop
    (1.611, 0.763, (1.544, 55.57)),
    (-10.607, 0.029, None),
    (-90.0, 0.19, (1.635, 23.91)),
    (2.765, 0.436, None),  # 5
    (0.0, 0.611, (1.535, 56.16)),
    (0.0, 0.461, None),
    (-15.593, 0.499, (1.544, 55.57)),
    (-1.287, 0.33, None),
    (-4.102, 0.397, (1.535, 56.16)),  # 10
    (1.583, 0.23, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.697, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.2568, 3.935e-04, -7.359e-03, -8.083e-03, -4.672e-03, 1.951e-02, -1.568e-02),
    3: (0.0, -7.719e-02, 3.516e-01, -6.794e-01, 8.398e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -1.91e-01, 6.296e-01, -9.878e-01, 1.121e+00, -7.857e-01, 2.355e-01),
    5: (-4.688, -1.032e-01, 3.274e-01, -3.343e-01, 2.949e-01, -1.589e-01, 5.025e-02),
    6: (0.0, -1.478e-01, 1.017e-02, -4.083e-02, 7.088e-02, -2.733e-02, 0.0),
    7: (0.0, -1.083e-01, -3.465e-03, -1.153e-02, 1.421e-02, 0.0, 0.0),
    8: (0.0, 1.64e-02, -6.561e-03, -2.031e-02, 7.328e-03, -1.084e-03, 0.0),
    9: (-4.616, -1.674e-03, 4.337e-02, -3.028e-02, 6.221e-03, -3.462e-04, 0.0),
    10: (0.0, -5.63e-02, 9.14e-03, 2.745e-03, -6.31e-04, 3.133e-05, 0.0),
    11: (-10.45, -7.074e-02, 2.387e-02, -6.641e-03, 1.006e-03, -7.712e-05, 2.355e-06),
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
