"""US10073255B2/example-2: camera lens, 16 elements, 12.24 mm, f/1.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 12.24 / 1.26
HALF_FIELD = 42.615

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.043, 2.75, (1.59282, 68.63)),  # 1
    (15.055, 5.47, None),
    (32.816, 3.0, (1.497, 81.61)),
    (11.82, 12.92, None),
    (-18.331, 1.51, (1.804, 46.57)),  # 5
    (-103.368, 2.85, (1.84666, 23.78)),
    (-31.726, 0.23, None),
    (82.178, 7.23, (1.6485, 53.02)),
    (-17.28, 1.5, (1.69895, 30.13)),
    (73.656, 2.79, (1.43875, 94.93)),  # 10
    (-610.867, 1.0, None),
    (0.0, 1.5, None),  # 12: stop
    (56.879, 5.3, (1.80518, 25.42)),
    (-59.444, 0.2, None),
    (46.254, 5.58, (1.497, 81.61)),  # 15
    (-65.174, 2.14, None),
    (-160.136, 6.0, (1.43875, 94.93)),
    (-20.354, 1.5, (1.6668, 33.05)),
    (42.211, 2.43, None),
    (-2987.084, 3.24, (1.8061, 40.88)),  # 20
    (-70.729, 0.2, None),
    (29.292, 8.51, (1.497, 81.61)),
    (-25.097, 1.98, None),
    (62.146, 2.0, (1.59282, 68.63)),
    (105.744, 0.8, (1.6668, 33.05)),  # 25
    (19.165, 5.8, None),
    (37.666, 4.0, (1.497, 81.61)),
    (-55.696, 9.4, None),
    (0.0, 4.11, (1.51633, 64.14)),
    (0.0, 2.05, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.25777e-06, 2.71488e-08, 2.37707e-10, -1.31085e-13),
    4: (-1.06, 3.84307e-05, 1.52123e-08, 1.39055e-09, -8.18815e-13),
    20: (0.0, -1.9114e-05, 6.65182e-08, 1.81417e-10, -2.82387e-13),
    21: (0.0, 5.42178e-06, 5.18614e-08, 3.35488e-10, -8.59916e-13),
    22: (0.0, 2.11946e-06, -2.98337e-08, 3.43568e-11, 0.0),
    23: (0.0, 1.05949e-05, -2.62754e-08, 9.64274e-11, 0.0),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
