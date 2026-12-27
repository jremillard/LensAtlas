"""US10983308B2/example-4: camera lens, 4 elements, 3.39 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.39 / 2
HALF_FIELD = 36.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.6018, 1.25, (1.8042, 46.5)),  # 1
    (2.6958, 4.8, None),
    (0.0, 0.0, None),  # 3: stop
    (4.2694, 3.25, (1.55332, 71.7)),
    (-8.2461, 0.8, None),  # 5
    (4.3326, 2.65, (1.618, 63.3)),
    (-4.3326, 0.6, (1.82115, 24.1)),
    (9.7222, 2.8354, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0327224, -6.02144e-05, 7.15236e-05, 2.4153e-05, -1.96383e-06, -4.2642e-08, -5.31044e-09),
    5: (-7.07866, 5.97417e-04, 4.65027e-04, -7.44752e-05, 1.92058e-05, 2.55924e-07, -1.77707e-07),
    8: (-105.829, 2.06596e-02, -5.60563e-03, 1.70685e-03, -2.84345e-04, 1.88378e-05, 0.0),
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
