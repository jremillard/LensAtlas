"""US8000035B2/example-3: camera lens, 12 elements, 24.7 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 24.7 / 1.44
HALF_FIELD = 41.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (70.0, 2.6, (1.804, 46.57)),  # 1
    (27.46, 6.04, None),
    (45.0, 2.1, (1.772499, 49.6)),
    (33.68, 0.2, (1.55389, 38.09)),
    (28.6, 6.5, None),  # 5
    (71.73, 1.6, (1.496999, 81.54)),
    (36.88, 8.58, None),
    (59.2, 6.5, (1.90366, 31.31)),
    (-201.97, 8.7, None),
    (-112.04, 1.3, (1.804, 46.57)),  # 10
    (85.44, 0.2, None),
    (35.99, 7.58, (1.816, 46.62)),
    (-54.18, 1.3, (1.86074, 23.06)),
    (-100.1, 9.48, None),
    (0.0, 7.0, None),  # 15: stop
    (-20.45, 1.3, (1.84666, 23.78)),
    (59.55, 6.0, (1.79668, 45.34)),
    (-53.33, 2.11, None),
    (-1673.35, 5.2, (1.772499, 49.6)),
    (-36.24, 0.2, None),  # 20
    (-71.75, 4.87, (1.804, 46.57)),
    (-30.85, 38.081754, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-1.0, -2.6481e-08, -8.9644e-09, 2.4197e-11, -4.4666e-14, 2.4401e-17),
    18: (0.0192, 1.7277e-05, 1.7819e-08, -4.0724e-11, 0.0, 0.0),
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
