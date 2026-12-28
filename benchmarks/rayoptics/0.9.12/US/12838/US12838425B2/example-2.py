"""US12838425B2/example-2: camera lens, 15 elements, 27.62 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 27.62 / 1.24
HALF_FIELD = 34.33

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (84.764, 1.3, (1.60311, 60.6)),  # 1
    (27.757, 11.0, None),
    (-35.589, 1.21, (1.497, 81.5)),
    (46.961, 3.5, None),
    (54.948, 10.94, (1.76385, 48.5)),  # 5
    (-27.209, 1.3, (1.85478, 24.8)),
    (-234.377, 0.2, None),
    (209.866, 4.51, (2.00069, 25.5)),
    (-96.169, 0.2, None),
    (295.467, 3.76, (1.76385, 48.5)),  # 10
    (-123.342, 10.04, None),
    (0.0, 10.03, None),  # 12: stop
    (-31.294, 2.0, (1.673, 38.3)),
    (43.809, 6.79, (1.8919, 37.1)),
    (-76.299, 5.0, None),  # 15
    (-42.414, 6.23, (1.43875, 94.7)),
    (-21.158, 1.0, (1.77047, 29.7)),
    (-35.162, 0.2, None),
    (35.666, 9.77, (1.43875, 94.7)),
    (-52.978, 0.2, None),  # 20
    (195.038, 4.44, (1.804, 46.5)),
    (-84.967, 1.45, None),
    (56.435, 5.11, (1.91082, 35.3)),
    (-165.698, 1.25, (1.77047, 29.7)),
    (28.523, 8.85, None),  # 25
    (-38.32, 1.2, (1.6516, 58.5)),
    (-57.201, 11.54, None),
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, -9.08036e-06, 2.48605e-09, 4.53982e-12, 1.97345e-13, -2.97642e-16),
    22: (0.0, -5.91166e-07, 5.59824e-09, 4.96338e-12, 1.93055e-13, -2.48779e-16),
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
# From surface 27, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
