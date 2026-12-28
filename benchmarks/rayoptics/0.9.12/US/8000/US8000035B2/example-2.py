"""US8000035B2/example-2: camera lens, 12 elements, 24.7 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 24.7 / 1.44
HALF_FIELD = 41.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (72.0, 2.6, (1.804, 46.57)),  # 1
    (27.5, 6.2, None),
    (45.0, 2.1, (1.772499, 49.6)),
    (34.1, 0.2, (1.55389, 38.09)),
    (28.6, 7.5, None),  # 5
    (64.43, 1.6, (1.496999, 81.54)),
    (35.37, 7.49, None),
    (56.25, 6.5, (1.90366, 31.31)),
    (-233.35, 8.67, None),
    (-106.99, 1.3, (1.804, 46.57)),  # 10
    (86.24, 0.2, None),
    (35.91, 7.54, (1.816, 46.62)),
    (-56.08, 1.3, (1.86074, 23.06)),
    (-98.62, 9.33, None),
    (0.0, 7.0, None),  # 15: stop
    (-20.59, 1.3, (1.84666, 23.78)),
    (48.93, 6.0, (1.79668, 45.34)),
    (-51.58, 2.37, None),
    (-941.51, 5.07, (1.804, 46.57)),
    (-37.73, 0.2, None),  # 20
    (-70.87, 4.92, (1.804, 46.57)),
    (-30.78, 38.093242, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-1.0, -4.5738e-07, -8.8294e-09, 2.2995e-11, -4.3579e-14, 2.4662e-17),
    18: (0.0192, 1.7173e-05, 1.8979e-08, -3.9056e-11, 0.0, 0.0),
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
