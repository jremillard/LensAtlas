"""US11971607B2/example-3: camera lens, 18 elements, 27.15 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 27.15 / 1.24
HALF_FIELD = 38.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (89.64, 3.0, (1.58313, 59.4)),  # 1
    (22.589, 10.5, None),
    (154.709, 1.8, (1.43875, 94.7)),
    (51.963, 2.45, None),
    (137.008, 4.99, (2.0509, 26.9)),  # 5
    (-80.946, 1.9, (1.60342, 38)),
    (78.372, 7.71, None),
    (-31.876, 2.0, (1.84666, 23.8)),
    (-53.441, 0.2, None),
    (206.499, 11.57, (1.804, 46.5)),  # 10
    (-25.972, 2.0, (1.6727, 32.1)),
    (-68.758, 3.54, None),
    (84.804, 4.83, (2.0509, 26.9)),
    (-182.815, 0.15, None),
    (58.378, 7.41, (1.43875, 94.7)),  # 15
    (-63.46, 1.7, (1.738, 32.3)),
    (40.508, 7.38, None),
    (0.0, 9.21, None),  # 18: stop
    (-43.165, 6.62, (1.43875, 94.7)),
    (-19.537, 1.4, (1.738, 32.3)),  # 20
    (-69.041, 0.2, None),
    (55.118, 10.36, (1.43875, 94.7)),
    (-38.085, 0.2, None),
    (305.015, 5.39, (1.85135, 40.1)),
    (-60.849, 1.2, None),  # 25
    (79.861, 6.81, (2.0509, 26.9)),
    (-73.677, 1.7, (1.738, 32.3)),
    (33.208, 2.95, None),
    (68.856, 12.74, (1.43875, 94.7)),
    (-24.165, 1.6, (1.834, 37.2)),  # 30
    (-107.315, 13.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.51278e-06, -4.93581e-09, -9.79334e-12, 2.74976e-14, -7.88423e-17),
    24: (0.0, -5.43925e-06, -2.67844e-10, 1.15219e-12, -1.07823e-14, 1.0765e-17),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
