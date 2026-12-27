"""US9958653B2/example-3: wide-angle lens, 12 elements, 12.37 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 12.37 / 1.41
HALF_FIELD = 45.855

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.0, 1.5, (1.59522, 67.74)),  # 1
    (13.648, 7.82, None),
    (92.631, 1.0, (1.497, 81.61)),
    (15.753, 4.52, None),
    (62.631, 3.78, (2.001, 29.13)),  # 5
    (-43.739, 1.0, (1.43875, 94.93)),
    (1300.324, 9.4, None),
    (-152.146, 1.2, (1.80518, 25.42)),
    (16.49, 5.57, (1.497, 81.61)),
    (-54.381, 4.05, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (50.45, 4.38, (2.001, 29.13)),
    (-32.93, 0.4, None),
    (34.206, 5.53, (1.59522, 67.74)),
    (-20.364, 1.2, (1.84666, 23.78)),  # 15
    (232.456, 2.32, None),
    (107.461, 1.2, (1.72903, 54.04)),
    (18.009, 6.43, None),
    (46.207, 5.77, (1.72903, 54.04)),
    (-15.866, 0.4, None),  # 20
    (-35.028, 1.0, (1.84666, 23.78)),
    (-267.948, 11.35, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.36094e-05, -6.27185e-08, 0.0),
    4: (0.0, -4.47225e-05, -2.03357e-07, -4.22299e-10),
    17: (0.0, 1.20627e-05, -2.61967e-07, 8.60374e-10),
    18: (0.0, 3.74036e-05, -2.14913e-07, 0.0),
    19: (0.0, 5.78649e-06, 8.61366e-08, -2.43718e-10),
    20: (0.0, 6.44174e-05, -3.77935e-08, 5.92557e-10),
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
