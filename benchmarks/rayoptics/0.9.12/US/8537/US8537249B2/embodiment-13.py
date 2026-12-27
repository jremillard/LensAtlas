"""US8537249B2/embodiment-13: camera lens, 14 elements, 41.2 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 41.2 / 4.12
HALF_FIELD = 15.1884

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.3991, 4.5704, (1.48749, 70.4)),  # 1
    (-343.0262, 0.15, None),
    (45.9094, 1.0, (1.85026, 32.3)),
    (31.9579, 5.0, (1.497, 81.6)),
    (90.3099, 1.3146, None),  # 5
    (-323.9893, 0.8, (1.8061, 33.3)),
    (13.502, 2.1606, (1.94595, 18)),
    (29.033, 1.3057, None),
    (-34.7538, 0.7, (1.8042, 46.5)),
    (154.0604, 17.2763, None),  # 10
    (17.4448, 3.8192, (1.73077, 40.5)),
    (1224.2257, 1.5039, None),
    (0.0, 1.5, None),  # 13: stop
    (30.587, 0.8, (1.90366, 31.3)),
    (11.475, 3.1328, (1.48749, 70.4)),  # 15
    (28.2596, 1.6, None),
    (19.2714, 5.0, (1.58913, 61.3)),
    (-17.2633, 0.7, (1.76182, 26.6)),
    (-28.1361, 2.6, None),
    (41.7576, 0.7, (1.7725, 49.6)),  # 20
    (16.8356, 20.4361, None),
    (-21.3638, 0.8, (1.8042, 46.5)),
    (288.2, 1.4965, None),
    (49.6096, 3.5826, (1.84666, 23.8)),
    (-58.1867, 15.049894, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.48157e-05, -1.02135e-07, -5.32997e-10, -3.87104e-11),
    12: (0.0, -7.26971e-06, 5.27317e-08, -4.12658e-09, -1.24227e-11),
    17: (0.0, -3.67976e-05, 1.80968e-07, -4.33876e-09, 3.84812e-11),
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
