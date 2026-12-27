"""US8934176B2/example-7: camera lens, 11 elements, 10.3 mm, f/3.64. RayOptics 0.9.12.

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
EPD = 10.3 / 3.64
HALF_FIELD = 39.39

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.0, 1.8, (1.7433, 49.32)),  # 1
    (8.5722, 5.23, None),
    (-31.9974, 0.8, (1.497, 81.54)),
    (25.7099, 0.15, None),
    (16.2678, 2.16, (1.84666, 23.78)),  # 5
    (33.0579, 17.8651, None),
    (27.356, 0.8, (1.79504, 28.69)),
    (12.7778, 2.62, (1.603, 65.44)),
    (-27.784, 2.3653, None),
    (0.0, 0.68, None),  # 10
    (10.6214, 2.34, (1.603, 65.44)),
    (28.5797, 1.86, None),
    (0.0, 1.1, None),  # 13: stop
    (-27.4165, 1.37, (1.82115, 24.06)),
    (-17.0648, 0.8, (1.755, 52.32)),  # 15
    (21.3149, 0.55, None),
    (0.0, 3.2097, None),
    (18.9858, 2.05, (1.6779, 54.89)),
    (-30.446, 0.15, None),
    (155.5536, 0.8, (1.85026, 32.35)),  # 20
    (12.8042, 2.38, (1.603, 65.44)),
    (-74.184, 15.475644, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1972, -2.1183e-06, -2.6605e-09, 1.1966e-09, -3.0855e-11),
    14: (-8.4148, 2.7745e-05, -2.0384e-06, -2.7176e-07, -9.6003e-09),
    19: (-0.7017, 1.588e-04, 1.8851e-06, -5.0971e-08, 8.8426e-10),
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
