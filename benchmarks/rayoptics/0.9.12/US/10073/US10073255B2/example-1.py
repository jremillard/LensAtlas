"""US10073255B2/example-1: camera lens, 16 elements, 12.24 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 12.24 / 1.24
HALF_FIELD = 41.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.299, 2.5, (1.48749, 70.23)),  # 1
    (15.371, 6.04, None),
    (34.878, 3.0, (1.497, 81.61)),
    (11.582, 15.06, None),
    (-22.117, 1.5, (1.804, 46.57)),  # 5
    (312.545, 2.5, (1.84666, 23.78)),
    (-62.694, 0.2, None),
    (89.489, 6.5, (1.65844, 50.86)),
    (-20.41, 1.5, (1.69895, 30.13)),
    (178.097, 3.9, (1.43875, 94.93)),  # 10
    (-48.985, 1.0, None),
    (0.0, 1.25, None),  # 12: stop
    (71.395, 4.31, (1.80518, 25.42)),
    (-99.001, 0.2, None),
    (57.394, 6.6, (1.497, 81.61)),  # 15
    (-56.686, 2.74, None),
    (-195.611, 5.83, (1.43875, 94.93)),
    (-23.388, 1.5, (1.6668, 33.05)),
    (-651.528, 1.96, None),
    (-67.77, 2.0, (1.8061, 40.88)),  # 20
    (-43.92, 0.2, None),
    (44.727, 7.79, (1.497, 81.61)),
    (-24.863, 2.0, None),
    (71.748, 1.87, (1.497, 81.61)),
    (100.0, 0.8, (1.71736, 29.52)),  # 25
    (18.234, 5.83, None),
    (43.45, 3.88, (1.497, 81.61)),
    (-49.551, 9.4, None),
    (0.0, 4.11, (1.51633, 64.14)),
    (0.0, 2.05, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -8.54431e-07, 2.92406e-08, 8.71166e-12, 5.96446e-14),
    4: (-0.915, 2.984e-05, 5.87514e-08, 5.70905e-10, -3.59278e-13),
    15: (0.0, 1.16127e-06, -3.18739e-09, 2.26403e-12, 0.0),
    16: (0.0, 6.73233e-06, -3.06451e-08, 5.06806e-11, 0.0),
    20: (0.0, -8.16392e-06, -5.09021e-08, 1.56178e-10, 0.0),
    21: (0.0, 1.79292e-05, -1.71235e-08, 1.86557e-10, 0.0),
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
