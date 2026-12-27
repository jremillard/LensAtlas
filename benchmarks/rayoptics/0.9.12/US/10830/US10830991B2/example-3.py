"""US10830991B2/example-3: wide-angle lens, 14 elements, 12 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 12 / 1.43
HALF_FIELD = 45.175

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.532, 2.0, (1.48749, 70.23)),  # 1
    (16.489, 4.0, None),
    (31.116, 2.0, (1.497, 81.61)),
    (9.958, 12.94, None),
    (-17.003, 1.5, (1.497, 81.61)),  # 5
    (-76.992, 4.38, (1.84666, 23.78)),
    (-39.331, 3.17, None),
    (46.215, 6.2, (1.72916, 54.68)),
    (-21.146, 1.5, (1.69895, 30.13)),
    (31.663, 3.46, (1.43875, 94.93)),  # 10
    (1873.641, 0.4, None),
    (30.282, 5.04, (1.80518, 25.42)),
    (-190.27, 1.2, None),
    (0.0, 1.2, None),  # 14: stop
    (40.175, 4.44, (1.43875, 94.93)),  # 15
    (-51.308, 0.4, None),
    (543.044, 4.77, (1.43875, 94.93)),
    (-18.15, 1.5, (1.64769, 33.79)),
    (72.975, 5.02, None),
    (-576.372, 2.0, (1.88202, 37.22)),  # 20
    (208.102, 0.4, None),
    (33.612, 7.78, (1.43875, 94.93)),
    (-15.137, 2.1, None),
    (-21.002, 2.0, (2.00069, 25.46)),
    (-24.744, 10.73, None),  # 25
    (0.0, 4.0, (1.51633, 64.1)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.33231e-05, -1.04214e-07, 6.27652e-10, 0.0),
    4: (-0.241, 6.68858e-06, -2.99234e-07, 3.41965e-10, 0.0),
    20: (0.0, -5.87962e-05, -3.15433e-07, 5.54064e-10, 0.0),
    21: (0.0, 4.8127e-06, -1.79503e-07, 1.84575e-09, -1.22394e-13),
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
