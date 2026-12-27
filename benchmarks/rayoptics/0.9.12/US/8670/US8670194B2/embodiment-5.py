"""US8670194B2/embodiment-5: camera lens, 8 elements, 14 mm, f/2.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 14 / 2.58
HALF_FIELD = 38.2841

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.0, 0.7, (1.60602, 57.4)),  # 1
    (7.0453, 2.5308, None),
    (10.6092, 1.6312, (1.834, 37.3)),
    (23.1487, 2.2104, None),
    (0.0, 2.1, None),  # 5: stop
    (0.0, 1.7567, None),
    (11.2799, 1.8165, (1.834, 37.3)),
    (18.9238, 2.5987, None),
    (-7.6599, 0.45, (1.80351, 25)),
    (-307.3545, 0.01, (1.56732, 42.8)),  # 10
    (-307.3545, 2.9638, (1.803, 46.5)),
    (-9.0988, 0.2, None),
    (23.0003, 2.928, (1.60602, 57.4)),
    (-18.2631, 1.6804, None),
    (-19.1459, 0.7, (1.684, 31.3)),  # 15
    (-47.6765, 14.62268, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.18e-04, 8.96e-06, -1.17e-07, 5.89e-10),
    2: (0.0, -3.26e-04, -2.44e-06, 3.94e-07, -7.49e-09),
    13: (0.0, -5.12e-05, -2.39e-06, 2.19e-08, -1.42e-10),
    14: (0.0, 1.34e-04, -1.58e-06, 2.67e-09, 2.13e-10),
    15: (3.54, 1.09e-04, 1e-07, 1.06e-08, 5.68e-11),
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
