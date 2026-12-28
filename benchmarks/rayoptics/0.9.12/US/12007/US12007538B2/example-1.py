"""US12007538B2/example-1: camera lens, 14 elements, 35 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 35 / 1.42
HALF_FIELD = 31.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (209.285, 1.8, (1.61602, 61.9)),  # 1
    (30.0, 5.43, None),
    (66.538, 8.76, (2.001, 29.1)),
    (-99.347, 1.5, (1.63624, 26.7)),
    (103.44, 5.0, None),  # 5
    (-96.421, 1.5, (1.58457, 31.1)),
    (91.325, 5.0, None),
    (72.037, 5.0, (1.77076, 46.6)),
    (-415.399, 5.0, None),
    (-36.664, 2.0, (1.61272, 29.5)),  # 10
    (52.878, 8.7, (1.72763, 54.7)),
    (-48.216, 5.0, None),
    (0.0, 1.5, None),  # 13: stop
    (29.908, 8.16, (1.7302, 54.4)),
    (-535.12, 0.1, None),  # 15
    (49.84, 4.7, (1.95906, 17.5)),
    (-211.981, 1.5, (1.86326, 22.1)),
    (30.0, 11.84, None),
    (-23.761, 1.5, (1.72387, 25.6)),
    (-196.275, 0.1, None),  # 20
    (107.513, 6.54, (1.79872, 42.7)),
    (-24.651, 2.0, None),
    (-44.747, 4.45, (1.44023, 89.7)),
    (-22.869, 0.53, None),
    (-32.794, 1.5, (2.001, 29.1)),  # 25
    (-200.0, 11.56, None),
    (0.0, 1.6, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 2.12947e-06, -8.16034e-10, 3.35328e-12, -1.4507e-14),
    18: (0.0, 1.2096e-05, 1.61249e-08, 1.56392e-10, 0.0),
    21: (0.0, -2.86484e-06, 3.12263e-08, 0.0, 0.0),
    22: (0.0, 1.48443e-05, 6.99081e-09, 9.72512e-11, 0.0),
    25: (0.906819, -6.61308e-06, -8.38243e-10, -7.6171e-11, 0.0),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
