"""US11262530B2/example-8: camera lens, 4 elements, 12 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 12 / 2.6
HALF_FIELD = 12.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (2.8946, 1.305, (1.544, 55.86)),
    (28.4522, 0.1973, None),
    (0.0, -0.1634, None),  # 4: stop
    (15.3702, 0.3321, (1.661, 20.37)),  # 5
    (4.9478, 1.477, None),
    (4.0881, 0.7572, (1.535, 55.66)),
    (3.0544, 1.012, None),
    (0.0, 0.3688, (1.661, 20.37)),
    (0.0, 0.0641, None),  # 10
    (6.0643, 0.3, (1.535, 55.66)),
    (4.9352, 0.788, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 3.9956, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.771667e-03, 3.195294e-04, -1.090329e-04, -9.725341e-06, 0.0, 0.0, 0.0),
    3: (0.0, -2.193891e-03, 1.246537e-03, -1.543791e-04, -1.833102e-05, 1.285392e-06, 1.794405e-07, 0.0),
    5: (0.0, -5.317759e-03, 2.939068e-03, 2.105347e-04, -1.265847e-04, 6.159471e-06, 0.0, 0.0),
    6: (-6.05, -1.550873e-03, 6.027491e-03, -1.346818e-03, 2.345925e-04, 8.236647e-05, -5.221581e-05, 5.969376e-06),
    7: (0.0, -8.469342e-03, -1.649764e-02, 3.186224e-02, -2.148406e-02, 7.791396e-03, -1.431143e-03, 9.824146e-05),
    8: (0.0, -4.040501e-02, 3.020201e-02, -1.180549e-02, 2.866936e-03, 1.105435e-03, -4.147172e-04, 0.0),
    9: (0.0, -8.016024e-02, 2.955546e-02, 2.642715e-02, -7.639896e-02, 5.817589e-02, -1.953787e-02, 2.503901e-03),
    10: (0.0, -2.469279e-01, 3.53842e-01, -2.969362e-01, 1.287777e-01, -2.688228e-02, 1.543597e-03, 1.824327e-04),
    11: (0.0, -3.287085e-01, 3.987325e-01, -3.033254e-01, 1.307088e-01, -3.164461e-02, 4.061342e-03, -2.167431e-04),
    12: (-9.0, -1.02171e-01, 3.814934e-02, 1.324256e-03, -1.158606e-02, 5.710189e-03, -1.170815e-03, 8.868237e-05),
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
