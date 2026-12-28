"""US9291800B2/example-2: wide-angle lens, 7 elements, 3 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 3 / 1.85
HALF_FIELD = 48.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.866, 0.8, (1.72916, 54.7)),  # 1
    (4.803, 1.11, None),
    (5.693, 0.8, (1.55332, 71.7)),
    (2.442, 5.21, None),
    (35.65, 1.87, (1.90366, 31.3)),  # 5
    (-10.719, 2.79, None),
    (0.0, 1.98, None),  # 7: stop
    (29.399, 0.8, (1.92286, 18.9)),
    (5.765, 2.82, (1.55332, 71.7)),
    (-9.831, 0.15, None),  # 10
    (24.395, 1.69, (1.51633, 64.1)),
    (-22.065, 0.1, None),
    (9.534, 1.91, (1.7725, 49.6)),
    (132.428, 3.99, None),
    (0.0, 0.5, (1.51633, 64.1)),  # 15
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.949449, 1.49704e-03, -1.99514e-04, 1.10616e-05, -3.91278e-07, 6.43519e-09),
    4: (-0.917463, 4.58466e-03, -4.11385e-04, 3.09367e-05, -2.81263e-06, 9.70174e-08),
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
