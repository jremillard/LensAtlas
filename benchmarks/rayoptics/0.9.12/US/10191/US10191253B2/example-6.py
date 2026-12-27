"""US10191253B2/example-6: camera lens, 13 elements, 24.59 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 24.59 / 1.29
HALF_FIELD = 25.815

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1822.498, 1.5, (1.48749, 70.23)),  # 1
    (24.046, 4.33, None),
    (104.293, 1.2, (1.497, 81.61)),
    (85.426, 0.4, None),
    (33.165, 6.73, (2.00069, 25.46)),  # 5
    (-41.379, 1.2, (1.58144, 40.75)),
    (21.826, 6.38, None),
    (-26.782, 1.2, (1.85478, 24.8)),
    (25.731, 7.42, (1.6968, 55.53)),
    (-36.641, 0.2, None),  # 10
    (52.705, 5.13, (1.72916, 54.68)),
    (-51.343, 0.2, None),
    (46.341, 3.42, (1.43875, 94.93)),
    (-290.158, 0.6, None),
    (0.0, 3.4, None),  # 15: stop
    (70.509, 1.2, (1.7432, 49.34)),
    (24.442, 12.53, None),
    (466.56, 3.82, (1.72916, 54.68)),
    (-36.184, 0.2, None),
    (22.789, 5.31, (2.001, 29.13)),  # 20
    (-224.725, 1.2, (1.85478, 24.8)),
    (16.31, 2.53, None),
    (40.941, 1.79, (1.72916, 54.68)),
    (84.296, 11.94, None),
    (0.0, 2.66, (1.51633, 64.14)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.20042e-05, 2.38213e-09, -2.73467e-12),
    4: (0.0, -5.23359e-07, 7.45881e-09, 1.61344e-11),
    16: (0.0, -1.14003e-05, 1.53037e-08, 0.0),
    17: (0.0, -7.07063e-06, 7.53398e-09, 0.0),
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
