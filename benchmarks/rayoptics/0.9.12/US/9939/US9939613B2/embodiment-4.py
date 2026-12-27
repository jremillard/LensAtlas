"""US9939613B2/embodiment-4: miniature camera lens, 5 elements, 2.558 mm, f/2.9. RayOptics 0.9.12.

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
EPD = 2.558 / 2.9
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.9222, 0.6, (1.72916, 54.7)),  # 1
    (6.705, 2.7, None),
    (-835.481, 0.84, (1.5346, 56.3)),
    (2.6692, 2.81, None),
    (11.0997, 3.09, (1.6345, 23.9)),  # 5
    (-8.8365, 0.45, None),
    (0.0, 0.06, None),  # 7: stop
    (4.6888, 2.1555, (1.68893, 31.2)),
    (1.1645, 2.9075, (1.55332, 71.7)),
    (-3.9511, 4.2156, None),  # 10
    (0.0, 0.9, (1.5168, 64.2)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (1000.0, 4.07645e-04, -3.7826e-07, -9.85094e-08, -1.33542e-08, -8.45609e-10, -7.49711e-12, -6.2543e-13),
    4: (-0.825858, 2.57983e-05, 2.23395e-04, 5.79271e-06, 3.72598e-06, 7.21702e-09, 0.0, 0.0),
    5: (-33.9245, 1.38898e-03, 1.2468e-04, -1.56215e-06, 4.29395e-06, 2.45888e-07, 0.0, 0.0),
    6: (1.10394, -8.14425e-04, 9.44115e-04, -3.93687e-05, 2.93378e-06, 5.03951e-08, -3.34428e-07, 5.75048e-07),
    8: (-2.5727, -9.82327e-04, 7.72242e-04, 1.89571e-04, -2.55084e-04, 1.39069e-04, 6.11709e-05, -4.97849e-05),
    9: (-0.939432, -7.58456e-03, 2.94691e-04, 9.79729e-04, -8.2644e-06, -3.64238e-05, 2.64487e-05, -8.11723e-06),
    10: (-1.90909, -1.11112e-03, 5.28479e-04, -1.2624e-04, -9.92121e-06, 2.82318e-06, 8.43271e-07, -3.14709e-07),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
