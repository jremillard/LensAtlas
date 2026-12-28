"""US10379325B2/example-2: camera lens, 14 elements, 34.63 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 34.63 / 1.45
HALF_FIELD = 31.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.155, 2.3, (1.58313, 59.38)),  # 1
    (26.439, 13.17, None),
    (-70.966, 2.0, (1.48749, 70.23)),
    (82.436, 2.5, None),
    (907.063, 7.56, (2.001, 29.13)),  # 5
    (-62.566, 2.01, None),
    (-42.191, 2.2, (1.76182, 26.52)),
    (403.338, 1.19, None),
    (70.579, 8.15, (1.91082, 35.25)),
    (-77.23, 0.15, None),  # 10
    (274.921, 8.82, (1.59522, 67.74)),
    (-32.028, 1.8, (1.67542, 34.82)),
    (-287.503, 7.2, None),
    (49.369, 5.46, (1.91082, 35.25)),
    (-202.046, 1.56, None),  # 15
    (-170.231, 1.6, (1.67542, 34.82)),
    (25.76, 2.76, (1.72916, 54.68)),
    (34.562, 5.93, None),
    (0.0, 7.07, None),  # 19: stop
    (-21.926, 3.32, (1.497, 81.54)),  # 20
    (-17.142, 1.6, (1.8, 29.84)),
    (-70.57, 0.15, None),
    (111.677, 7.23, (1.59522, 67.74)),
    (-30.044, 0.15, None),
    (-152.673, 5.22, (1.85135, 40.1)),  # 25
    (-38.596, 38.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.04435e-06, -2.0631e-09, 5.32852e-13, -4.53635e-15),
    25: (0.0, -7.68375e-06, -2.55253e-09, 1.22839e-12, -1.12763e-14),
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
