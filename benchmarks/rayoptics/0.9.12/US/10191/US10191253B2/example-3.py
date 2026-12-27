"""US10191253B2/example-3: camera lens, 14 elements, 17.27 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 17.27 / 1.28
HALF_FIELD = 36.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.0, 1.5, (1.48749, 70.23)),  # 1
    (15.94, 6.68, None),
    (117.273, 1.2, (1.58313, 59.38)),
    (43.893, 5.24, (2.00069, 25.46)),
    (-32.953, 1.2, (1.58144, 40.75)),  # 5
    (17.981, 6.43, None),
    (-16.1, 1.2, (1.80518, 25.42)),
    (38.948, 6.76, (1.72916, 54.68)),
    (-25.538, 0.2, None),
    (-113.515, 2.27, (2.001, 29.13)),  # 10
    (-45.425, 0.2, None),
    (60.466, 5.42, (1.72916, 54.68)),
    (-43.382, 0.7, None),
    (0.0, 0.4, None),  # 14: stop
    (31.583, 2.76, (1.497, 81.61)),  # 15
    (70.705, 3.77, None),
    (80.495, 1.2, (1.854, 40.39)),
    (21.402, 8.42, None),
    (59.511, 6.44, (1.43875, 94.93)),
    (-27.694, 0.2, None),  # 20
    (126.85, 3.39, (1.58313, 59.38)),
    (-46.638, 0.2, None),
    (56.417, 2.63, (1.43875, 94.93)),
    (-173.464, 2.57, None),
    (-52.866, 1.5, (1.84666, 23.78)),  # 25
    (-335.063, 11.34, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.42073e-05, 1.41551e-08, -4.10807e-11),
    17: (0.0, -2.78668e-05, 3.74803e-08, -5.39959e-11),
    18: (0.0, -2.14468e-05, 1.51713e-08, -9.12361e-11),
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
