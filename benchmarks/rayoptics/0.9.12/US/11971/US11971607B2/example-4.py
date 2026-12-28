"""US11971607B2/example-4: camera lens, 18 elements, 24.74 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 24.74 / 1.24
HALF_FIELD = 41.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.059, 3.0, (1.58313, 59.4)),  # 1
    (26.502, 5.44, None),
    (47.172, 1.8, (1.65844, 50.9)),
    (25.291, 5.99, None),
    (56.673, 5.29, (2.0509, 26.9)),  # 5
    (-365.182, 1.7, (1.497, 81.5)),
    (28.121, 9.81, None),
    (-31.467, 1.6, (1.6727, 32.1)),
    (-66.341, 0.2, None),
    (3316.11, 1.7, (1.71736, 29.5)),  # 10
    (33.562, 10.28, (1.83481, 42.7)),
    (-63.767, 6.46, None),
    (83.416, 7.5, (1.83481, 42.7)),
    (-79.688, 0.15, None),
    (60.729, 4.83, (1.59522, 67.7)),  # 15
    (-209.237, 1.5, (1.738, 32.3)),
    (39.046, 5.25, None),
    (0.0, 8.71, None),  # 18: stop
    (-34.967, 6.32, (1.43875, 94.7)),
    (-18.606, 1.4, (1.738, 32.3)),  # 20
    (-55.555, 0.2, None),
    (48.077, 11.14, (1.43875, 94.7)),
    (-39.194, 0.2, None),
    (152.779, 5.38, (1.85135, 40.1)),
    (-68.287, 1.18, None),  # 25
    (69.69, 5.19, (1.92286, 20.9)),
    (-193.154, 1.7, (1.738, 32.3)),
    (26.395, 2.09, None),
    (34.751, 12.93, (1.43875, 94.7)),
    (-39.169, 1.6, (1.834, 37.2)),  # 30
    (-655.657, 13.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.05881e-06, -5.00184e-09, -2.62387e-12, 8.51559e-15, -2.42125e-17),
    24: (0.0, -6.24099e-06, -7.48924e-10, -2.25523e-12, -3.99031e-15, 1.50873e-18),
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
