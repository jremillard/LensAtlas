"""US8537249B2/embodiment-7: camera lens, 13 elements, 14.42 mm, f/3.61. RayOptics 0.9.12.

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
EPD = 14.42 / 3.61
HALF_FIELD = 39.9647

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.9608, 1.0, (1.84666, 23.8)),  # 1
    (20.4321, 5.6882, (1.772, 50)),
    (409.9525, 1.0644, None),
    (401.629, 0.85, (1.91082, 35.2)),
    (9.7821, 3.9654, None),  # 5
    (-24.9005, 1.0, (1.694, 56.3)),
    (31.5645, 0.15, None),
    (20.338, 1.9991, (1.94595, 18)),
    (130.772, 14.9577, None),
    (10.4356, 2.1189, (1.70154, 41.1)),  # 10
    (19.5283, 0.15, None),
    (9.9763, 0.5, (1.90366, 31.3)),
    (6.4991, 2.3793, (1.512, 52.1)),
    (12.9735, 2.2636, None),
    (0.0, 3.5, None),  # 15: stop
    (17.0523, 3.1893, (1.5425, 62.9)),
    (-10.1879, 0.5, (1.78472, 25.7)),
    (-16.0374, 3.2037, None),
    (18.5254, 0.6, (1.8061, 33.3)),
    (10.9853, 4.3231, None),  # 20
    (-17.0297, 0.6, (1.8061, 33.3)),
    (-32.9561, 2.1836, None),
    (131.4028, 3.8636, (1.81, 41)),
    (-34.0204, 14.729081, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.44108e-06, 0.0),
    6: (0.0, 1.44389e-05, 1.22266e-07),
    14: (0.0, 1.70402e-04, 1.61644e-06),
    16: (0.0, -8.3786e-05, 3.14354e-07),
    24: (0.0, 3.17288e-06, -1.72491e-08),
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
