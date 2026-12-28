"""US10754169B2/embodiment-4: camera lens, 15 elements, 84 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 84 / 1.45
HALF_FIELD = 14.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.898, 5.5, (2.001, 29.1)),  # 1
    (121.347, 0.15, None),
    (60.105, 9.32, (1.43875, 94.9)),
    (444.575, 0.15, None),
    (54.868, 4.17, (1.76385, 48.5)),  # 5
    (78.619, 2.65, None),
    (230.427, 1.8, (1.738, 32.3)),
    (34.71, 18.99, None),
    (67.494, 1.2, (1.76182, 26.5)),
    (27.221, 9.15, (1.8515, 40.8)),  # 10
    (273.577, 2.5, None),
    (0.0, 1.5, None),  # 12: stop
    (251.3, 1.0, (1.76182, 26.5)),
    (39.817, 5.93, None),
    (-58.186, 1.0, (1.65412, 39.7)),  # 15
    (46.779, 5.2, (1.92286, 20.9)),
    (-357.384, 1.24, None),
    (99.843, 8.01, (1.497, 81.5)),
    (-33.678, 1.2, (1.69895, 30.1)),
    (45.038, 4.34, (1.91082, 35.3)),  # 20
    (186.083, 0.73, None),
    (138.779, 7.29, (2.001, 29.1)),
    (-39.345, 1.4, (1.68893, 31.1)),
    (33.729, 8.54, (1.8322, 40.1)),
    (-224.48, 37.99, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    25: (35.2232, 3.1456e-06, 1.32292e-09, -1.17149e-12, 1.73525e-15),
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
