"""US9958653B2/example-2: wide-angle lens, 14 elements, 12.22 mm, f/1.28. RayOptics 0.9.12.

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
EPD = 12.22 / 1.28
HALF_FIELD = 46.155

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.044, 1.5, (1.48749, 70.23)),  # 1
    (20.661, 2.17, None),
    (23.93, 1.5, (1.497, 81.61)),
    (16.138, 5.37, None),
    (21.611, 1.5, (1.8061, 40.92)),  # 5
    (11.913, 2.85, None),
    (24.962, 3.44, (2.001, 29.13)),
    (53.374, 0.4, None),
    (34.784, 5.15, (2.001, 29.13)),
    (-53.257, 1.0, (1.54814, 45.79)),  # 10
    (14.97, 11.39, None),
    (-28.403, 1.2, (1.85478, 24.8)),
    (20.951, 6.03, (1.72, 43.69)),
    (-33.655, 0.8, None),
    (0.0, 0.4, None),  # 15: stop
    (49.077, 5.33, (1.91082, 35.25)),
    (-31.682, 0.4, None),
    (45.282, 6.08, (1.497, 81.61)),
    (-19.966, 1.2, (2.001, 29.13)),
    (-55.421, 2.4, None),  # 20
    (-342.302, 1.2, (1.7432, 49.34)),
    (41.214, 7.06, None),
    (47.308, 5.7, (1.6935, 53.21)),
    (-19.021, 0.4, None),
    (-62.081, 2.0, (1.8, 29.84)),  # 25
    (-1714.984, 11.27, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -3.99414e-05, -5.18429e-08, 6.69658e-14),
    6: (-0.577, -4.36841e-05, -1.9553e-07, 3.83789e-11),
    21: (0.0, 6.67877e-05, -1.58982e-07, 4.64529e-10),
    22: (0.0, 7.70376e-05, -5.50923e-08, 5.33851e-10),
    23: (0.0, -1.24954e-05, 8.81283e-08, 9.00353e-12),
    24: (0.0, 4.48788e-05, -4.0073e-08, 3.07057e-10),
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
