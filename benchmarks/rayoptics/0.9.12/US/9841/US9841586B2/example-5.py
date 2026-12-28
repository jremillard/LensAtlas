"""US9841586B2/example-5: camera lens, 7 elements, 24.15 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 24.15 / 1.78
HALF_FIELD = 24.1239

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.7164, 3.7075, (1.94595, 18)),  # 1
    (178.4678, 1.8488, None),
    (-255.1506, 0.7, (1.84666, 23.8)),
    (11.7397, 15.1709, None),
    (-273.4632, 5.36, (1.5338, 55.6)),  # 5
    (-19.3263, 1.0357, None),
    (0.0, 1.4643, None),  # 7: stop
    (28.3956, 4.1482, (1.72916, 54.7)),
    (-89.348, 1.3821, None),
    (42.8199, 2.3589, (1.6355, 23.9)),  # 10
    (10.5936, 7.4461, None),
    (22.1421, 5.911, (1.5338, 55.6)),
    (-24.3895, 7.6193, None),
    (-14.8482, 0.8, (1.5168, 64.2)),
    (-30.3507, 10.4301, None),  # 15
    (0.0, 4.2, (1.5168, 64.2)),
    (0.0, 0.99272, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (-14.0898, -4.06632e-05, 5.24314e-07, -1.82351e-08, 2.58975e-10, -6.08695e-13, -1.20636e-14, 7.23165e-17),
    6: (-1.07472, -3.07368e-05, -7.85089e-08, 2.97635e-10, -1.04537e-10, 2.75209e-12, -2.53195e-14, 8.30044e-17),
    10: (12.1551, -2.15878e-04, 2.35425e-06, -2.98953e-08, 7.56047e-11, 5.37545e-12, -7.93906e-14, 3.37126e-16),
    11: (-0.598312, -2.46478e-04, 3.41e-06, -3.62066e-08, -8.31722e-10, 3.90458e-11, -5.34728e-13, 2.51787e-15),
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
