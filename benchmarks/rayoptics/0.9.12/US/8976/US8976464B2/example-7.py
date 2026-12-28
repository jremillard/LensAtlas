"""US8976464B2/example-7: miniature camera lens, 4 elements, 1.54 mm, f/2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.54 / 2.22
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.01, None),  # 1: stop
    (1.387, 0.407, (1.5438, 55.57)),
    (-1.203, 0.131, None),
    (-0.877, 0.203, (1.6142, 25.58)),
    (200.0, 0.09, None),  # 5
    (-1.364, 0.351, (1.5438, 55.57)),
    (-0.484, 0.023, None),
    (0.955, 0.325, (1.5438, 55.57)),
    (0.465, 0.3, None),
    (0.0, 0.3, (1.5168, 64.2)),  # 10
    (0.0, 0.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.262e-01, -8.6e+00, 4.918e+01, -2.104e+02, -2.629e+02, 0.0, 0.0),
    3: (0.0, -1.959e+00, -8.374e-02, 1.161e+01, -4.898e+01, 0.0, 0.0, 0.0),
    4: (0.0, -4.535e+00, 1.501e+01, 3.159e+01, -1.953e+02, 2.779e+02, 0.0, 0.0),
    5: (0.0, -1.219e+00, -1.472e+00, 2.275e+01, -5.917e+01, 4.425e+01, 0.0, 0.0),
    6: (0.0, 2.988e+00, -1.407e+01, 2.802e+01, -6.535e+00, -4.541e+01, 0.0, 0.0),
    7: (-3.319, -2.657e-01, 5.42e+00, -2.116e+01, 3.455e+01, 3.289e+01, -1.723e+02, 1.508e+02),
    8: (0.0, -1.118e+00, -1.716e-01, 2.545e+00, -3.32e+00, -1.236e+00, 5.651e+00, -3.487e+00),
    9: (-4.643, -5.533e-01, 8.722e-01, -1.345e+00, 1.532e+00, -1.215e+00, 5.699e-01, -1.171e-01),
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
