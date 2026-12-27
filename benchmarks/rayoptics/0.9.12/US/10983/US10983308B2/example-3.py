"""US10983308B2/example-3: camera lens, 4 elements, 3.38 mm, f/1.98. RayOptics 0.9.12.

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
EPD = 3.38 / 1.98
HALF_FIELD = 36.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.7532, 1.0, (1.72916, 54.7)),  # 1
    (2.8259, 5.19, None),
    (0.0, 0.0, None),  # 3: stop
    (4.1573, 3.4, (1.55332, 71.7)),
    (-8.8716, 0.1, None),  # 5
    (4.7063, 2.8, (1.59282, 68.7)),
    (-4.7063, 0.84, (1.82115, 24.1)),
    (11.142, 2.8139, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-0.0210398, -2.06343e-04, 5.80482e-05, 2.39433e-05, -2.20384e-06, -6.299e-08, -6.74156e-09),
    5: (-9.37857, 7.31715e-04, 3.84169e-04, -7.88239e-05, 2.24097e-05, 7.31955e-07, -3.22748e-07),
    8: (-123.853, 1.93153e-02, -5.37485e-03, 1.77277e-03, -3.09542e-04, 2.22329e-05, 0.0),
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
