"""US8670194B2/embodiment-4: camera lens, 7 elements, 14.45 mm, f/2.58. RayOptics 0.9.12.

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
EPD = 14.45 / 2.58
HALF_FIELD = 37.2974

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.9099, 0.7, (1.60602, 57.4)),  # 1
    (8.2316, 3.2432, None),
    (12.6391, 2.0108, (1.8045, 39.6)),
    (112.869, 2.0198, None),
    (0.0, 3.6808, None),  # 5: stop
    (0.0, 1.6984, None),
    (-5.7604, 0.45, (1.74077, 27.8)),
    (-87.7837, 0.01, (1.56732, 42.8)),
    (-87.7837, 2.6512, (1.8042, 46.5)),
    (-8.1685, 0.2, None),  # 10
    (24.5054, 4.4, (1.60602, 57.4)),
    (-11.0642, 1.8894, None),
    (-19.9882, 0.7, (1.684, 31.3)),
    (-105.1177, 15.045313, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.85e-04, 4.42e-06, -5.27e-08, 2.86e-10),
    2: (0.0, -2.87e-04, -3.56e-07, 6.41e-08, -1.14e-09),
    11: (0.0, -6.37e-05, 3.64e-07, -2.81e-09, 3.77e-11),
    12: (0.0, 1.47e-04, 8.71e-07, -1.25e-08, 1.53e-10),
    13: (2.83, 5.75e-05, 7.16e-07, -7.82e-09, 8.78e-11),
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
