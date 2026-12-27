"""US10830991B2/example-2: camera lens, 14 elements, 12.33 mm, f/1.43. RayOptics 0.9.12.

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
EPD = 12.33 / 1.43
HALF_FIELD = 44.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.359, 1.5, (1.48749, 70.23)),  # 1
    (17.447, 4.0, None),
    (28.0, 1.05, (1.497, 81.61)),
    (10.998, 12.21, None),
    (-23.269, 2.78, (1.804, 46.57)),  # 5
    (-263.331, 7.0, (1.84666, 23.78)),
    (-48.151, 2.94, None),
    (34.802, 4.7, (1.6968, 55.53)),
    (-69.074, 4.34, None),
    (-29.726, 1.0, (1.69895, 30.13)),  # 10
    (24.142, 5.42, (1.43875, 94.93)),
    (-69.211, 0.4, None),
    (43.592, 5.43, (1.80518, 25.42)),
    (-66.668, 1.2, None),
    (0.0, 1.2, None),  # 15: stop
    (23.844, 6.23, (1.497, 81.61)),
    (-40.207, 0.4, None),
    (128.972, 3.47, (1.43875, 94.93)),
    (-28.86, 1.5, (1.64769, 33.79)),
    (22.338, 6.68, None),  # 20
    (-25.599, 1.5, (1.88202, 37.22)),
    (-35.024, 0.74, None),
    (40.421, 6.59, (1.43875, 94.93)),
    (-15.529, 2.1, None),
    (-22.517, 2.0, (2.00069, 25.46)),  # 25
    (-25.897, 10.75, None),
    (0.0, 4.0, (1.51633, 64.1)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.97524e-05, -6.94238e-08, 3.0228e-10),
    4: (-0.346, 2.695e-06, -1.37276e-07, -9.7137e-11),
    16: (0.0, -4.2354e-06, -1.84329e-09, -1.18407e-10),
    17: (0.0, 1.83935e-05, -6.52797e-08, 1.06552e-10),
    22: (0.0, 4.6877e-05, 1.64627e-07, 6.00709e-10),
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
