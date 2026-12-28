"""US9417436B2/example-4: camera lens, 14 elements, 34.3 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 34.3 / 1.45
HALF_FIELD = 32.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (84.113, 3.67, (1.58313, 59.4)),  # 1
    (27.189, 12.0, None),
    (-142.418, 1.93, (1.48749, 70.2)),
    (56.221, 3.57, None),
    (306.637, 4.38, (1.91082, 35.3)),  # 5
    (-107.662, 4.63, None),
    (-42.576, 1.84, (1.58144, 40.8)),
    (153.188, 0.15, None),
    (68.596, 8.13, (1.883, 40.8)),
    (-78.813, 0.2, None),  # 10
    (116.533, 8.32, (1.497, 81.5)),
    (-39.443, 1.2, (1.738, 32.3)),
    (-99.315, 7.29, None),
    (43.208, 5.78, (1.91082, 35.3)),
    (1115.555, 1.24, None),  # 15
    (223.896, 4.01, (1.618, 63.3)),
    (-128.145, 1.56, (1.738, 32.3)),
    (29.822, 5.81, None),
    (0.0, 6.96, None),  # 19: stop
    (-21.015, 4.04, (1.497, 81.5)),  # 20
    (-16.448, 1.5, (1.69895, 30.1)),
    (-54.637, 0.15, None),
    (98.619, 7.64, (1.59522, 67.7)),
    (-31.682, 0.15, None),
    (-105.584, 4.34, (1.854, 40.4)),  # 25
    (-39.728, 38.996558, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.57357e-06, -2.21246e-09, -5.09498e-12, 1.13515e-14, -1.8841e-17),
    25: (0.0, -7.47181e-06, -9.29399e-10, -6.94083e-12, 4.32235e-15, -3.97435e-18),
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
