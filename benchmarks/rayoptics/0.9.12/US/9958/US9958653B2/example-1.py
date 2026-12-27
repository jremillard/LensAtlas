"""US9958653B2/example-1: wide-angle lens, 14 elements, 12.37 mm, f/1.29. RayOptics 0.9.12.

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
EPD = 12.37 / 1.29
HALF_FIELD = 45.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.0, 1.5, (1.48749, 70.23)),  # 1
    (15.91, 4.92, None),
    (22.804, 1.5, (1.497, 81.61)),
    (13.911, 5.69, None),
    (46.637, 1.5, (1.7432, 49.34)),  # 5
    (18.515, 3.21, None),
    (129.872, 2.66, (2.001, 29.13)),
    (-86.634, 0.4, None),
    (33.953, 4.06, (2.001, 29.13)),
    (-103.511, 1.0, (1.54814, 45.79)),  # 10
    (18.116, 7.11, None),
    (-43.091, 1.2, (1.84666, 23.78)),
    (18.546, 6.63, (1.72, 43.69)),
    (-54.065, 1.4, None),
    (0.0, 1.0, None),  # 15: stop
    (65.628, 6.75, (1.91082, 35.25)),
    (-28.862, 0.4, None),
    (39.343, 7.33, (1.497, 81.61)),
    (-20.569, 1.2, (2.001, 29.13)),
    (-53.055, 2.1, None),  # 20
    (76.582, 1.2, (1.7432, 49.34)),
    (22.423, 6.05, None),
    (44.175, 6.76, (1.61881, 63.85)),
    (-17.602, 0.4, None),
    (-52.627, 1.5, (1.80518, 25.42)),  # 25
    (-117478.336, 11.34, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.8437e-05, -5.06577e-08, -3.20158e-10, -1.50045e-12),
    21: (0.0, 1.32953e-05, -6.53919e-08, 3.2008e-10, 0.0),
    22: (0.0, 3.17365e-05, -6.64637e-08, 5.90911e-10, 0.0),
    24: (0.0, 4.95207e-05, -7.03512e-08, 2.17058e-10, 0.0),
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
