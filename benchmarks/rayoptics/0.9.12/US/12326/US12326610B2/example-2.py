"""US12326610B2/example-2: camera lens, 10 elements, 48.891 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 48.891 / 1.83
HALF_FIELD = 23.8296

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (57.5607, 2.5436, (1.999, 18)),  # 1
    (73.6689, 0.3, None),
    (29.9744, 1.2, (1.497, 81.6)),
    (20.7562, 8.6505, None),
    (-26.234, 1.2, (1.65166, 30.6)),  # 5
    (35.1901, 0.01, (1.56732, 42.8)),
    (35.1901, 5.3579, (1.64068, 60.6)),
    (-285.3508, 0.738, None),
    (0.0, 2.87, None),  # 9: stop
    (69.0593, 9.8066, (1.59788, 64.7)),  # 10
    (-44.5761, 0.9999, None),
    (43.1625, 7.6413, (1.5157, 55.8)),
    (-65.8124, 1.8, None),
    (24.1333, 2.1848, (1.51607, 56.3)),
    (15.757, 16.3945, None),  # 15
    (532.3777, 7.4026, (1.5157, 55.8)),
    (-34.6413, 13.5717, None),
    (-23.017, 1.8865, (1.85057, 20.8)),
    (-52.4368, 13.3419, None),
    (0.0, 2.1, (1.5168, 64.2)),  # 20
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -1.55697e-06, 8.96331e-09, 1.85826e-13, 4.31685e-15),
    13: (0.0, 9.78416e-06, 6.08302e-09, 0.0, 0.0),
    14: (0.0, -3.15483e-05, -2.40821e-09, -7.4127e-12, 0.0),
    15: (-1.42129, 4.29968e-06, -1.56481e-08, 2.83556e-11, 0.0),
    16: (0.0, 2.68728e-05, -7.77296e-09, 9.37812e-12, 0.0),
    17: (0.0, 1.45815e-05, -9.8364e-09, 2.93509e-11, -2.74094e-14),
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
