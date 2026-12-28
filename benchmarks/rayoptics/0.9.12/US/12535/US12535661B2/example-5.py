"""US12535661B2/example-5: camera lens, 8 elements, 12.8 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 12.8 / 1.3
HALF_FIELD = 32.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.592, 1.0, (2.001, 29.1)),  # 1
    (35.757, 2.22, None),
    (-12.45, 0.49, (1.64769, 33.8)),
    (18.208, 1.0, None),
    (0.0, -0.87, None),  # 5: stop
    (12.197, 2.94, (1.85135, 40.1)),
    (-16.387, 0.1, None),
    (118.52, 2.02, (1.72916, 54.7)),
    (-11.807, 0.49, (1.8081, 22.8)),
    (14.19, 0.47, None),  # 10
    (16.029, 0.5, (1.78472, 25.7)),
    (8.467, 4.23, (2.001, 29.1)),
    (-71.075, 4.53, None),
    (25.229, 1.1, (1.5311, 55.9)),
    (7.268, 1.06, None),  # 15
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.14931e-04, 4.45417e-07, -2.36743e-08, 0.0, 0.0),
    7: (0.0, 5.95842e-05, 2.16407e-07, -1.41825e-08, 0.0, 0.0),
    14: (0.0, -6.87777e-03, 2.46251e-04, -7.49558e-06, 9.35756e-08, 0.0),
    15: (0.0, -6.38748e-03, 2.48242e-04, -7.63309e-06, 1.27959e-07, -9.02853e-10),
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
