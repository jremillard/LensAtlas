"""US9411130B2/embodiment-5: miniature camera lens, 6 elements, 7.504 mm, f/1.88. RayOptics 0.9.12.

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
EPD = 7.504 / 1.88
HALF_FIELD = 33.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.398, 1.26, (1.53113, 55.75)),  # 1
    (-24.515, 0.1, None),
    (0.0, 0.135, None),  # 3: stop
    (4.927, 0.6, (1.65055, 21.53)),
    (2.475, 0.816, None),  # 5
    (-98.855, 0.88, (1.53113, 55.75)),
    (-18.588, 0.15, None),
    (10.78, 0.63, (1.65055, 21.53)),
    (11.46, 0.464, None),
    (-11.723, 1.0, (1.53113, 55.75)),  # 10
    (-3.053, 0.15, None),
    (8.268, 1.12, (1.53113, 55.75)),
    (2.427, 0.67, None),
    (0.0, 0.8, (1.5168, 64.2)),
    (0.0, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.256e-04, -8.649e-05, 3.22e-05, -3.001e-06, 0.0),
    2: (0.0, 2.341e-03, 9.344e-04, -3.183e-04, 3.061e-05, 0.0),
    4: (0.0, -1.829e-02, 4.958e-03, -1.063e-03, 8.783e-05, 0.0),
    5: (0.0, -2.741e-02, 5.649e-03, -1.187e-03, 1.075e-04, 0.0),
    6: (0.0, -5.129e-03, -3.758e-04, 4.468e-05, 9.191e-05, 0.0),
    7: (0.0, -2.051e-02, 1.16e-03, 2.48e-05, 6.134e-05, 0.0),
    8: (0.0, -2.352e-02, 3.7e-04, 5.309e-04, -5.273e-05, 0.0),
    9: (0.0, -2.057e-02, 1.136e-03, 1.409e-04, -1.441e-05, 0.0),
    10: (0.0, -1.1e-02, 1.633e-03, -5.138e-05, -7.724e-07, 0.0),
    11: (-6.384, -7.934e-03, 2.72e-03, -2.21e-04, 5.83e-06, 0.0),
    12: (-12.19, -1.848e-02, 2.102e-03, -9.82e-05, 1.667e-06, 0.0),
    13: (-5.346, -1.213e-02, 1.124e-03, -8.094e-05, 2.996e-06, -4.82e-08),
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
