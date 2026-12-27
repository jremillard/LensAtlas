"""US10073255B2/example-3: camera lens, 15 elements, 17.15 mm, f/1.26. RayOptics 0.9.12.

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
EPD = 17.15 / 1.26
HALF_FIELD = 33.035

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.026, 2.5, (1.48749, 70.23)),  # 1
    (15.89, 6.59, None),
    (49.38, 2.5, (1.497, 81.61)),
    (14.883, 3.78, None),
    (36.123, 5.5, (2.001, 29.13)),  # 5
    (-46.913, 1.27, (1.6398, 34.46)),
    (22.472, 6.1, None),
    (-17.446, 1.5, (1.673, 38.15)),
    (99.74, 3.0, (1.59349, 67)),
    (-152.014, 0.23, None),  # 10
    (-672.762, 4.69, (1.762, 40.1)),
    (-28.555, 1.0, None),
    (0.0, 1.5, None),  # 13: stop
    (44.126, 8.18, (1.59282, 68.63)),
    (-44.126, 0.2, None),  # 15
    (81.931, 6.16, (1.437, 95.1)),
    (-45.479, 1.47, (1.80518, 25.42)),
    (-140.099, 0.2, None),
    (46.606, 2.5, (1.7432, 49.34)),
    (32.114, 2.48, None),  # 20
    (47.549, 8.52, (1.497, 81.61)),
    (-28.01, 1.98, None),
    (167.629, 2.05, (1.84666, 23.78)),
    (-167.629, 1.0, (1.6727, 32.1)),
    (20.452, 7.91, None),  # 25
    (30.472, 4.88, (1.59282, 68.63)),
    (-58.696, 11.14, None),
    (0.0, 4.11, (1.51633, 64.14)),
    (0.0, 2.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.102e-05, -2.6198e-08, 1.23579e-10),
    4: (-1.01, 3.30747e-05, -9.37804e-09, 8.11522e-11),
    19: (0.0, 1.16974e-05, -7.20617e-08, -6.2213e-11),
    20: (0.0, 3.12669e-05, -3.36762e-08, 1.97108e-11),
    21: (0.0, 5.76048e-06, 3.945e-08, 1.1164e-10),
    22: (0.0, 1.09484e-05, -2.61853e-08, 7.66353e-12),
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
