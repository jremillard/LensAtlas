"""US7940478B2/example-1-5: camera lens, 5 elements, 14.26 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 14.26 / 2.92
HALF_FIELD = 31.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.352, 0.9, (1.6779, 54.89)),  # 1
    (4.8208, 0.45, None),
    (5.9177, 1.85, (1.816, 46.62)),
    (15.9734, 0.35, None),
    (0.0, 1.95, None),  # 5
    (0.0, 1.6152, None),  # 6: stop
    (0.0, 1.6, None),
    (-4.6847, 0.9, (1.8081, 22.76)),
    (-18.5193, 3.04, (1.816, 46.62)),
    (-6.7523, 0.2, None),  # 10
    (19.5054, 3.1, (1.6691, 55.42)),
    (-28.1863, 8.0762, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 1.5, None),
    (0.0, 1.87, (1.51633, 64.14)),  # 15
    (0.0, 0.4, None),
    (0.0, 0.7, (1.51633, 64.14)),
    (0.0, 0.500311, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.2502, 3.2855e-03, -1.1017e-04, 6.2421e-06, -1.6029e-07),
    12: (2.4908, 1.4959e-04, -3.4328e-07, 5.03e-09, -5.9841e-11),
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
