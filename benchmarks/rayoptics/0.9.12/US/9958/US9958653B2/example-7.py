"""US9958653B2/example-7: camera lens, 12 elements, 17.53 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 17.53 / 1.29
HALF_FIELD = 35.245

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5148.256, 1.5, (1.48749, 70.23)),  # 1
    (18.807, 6.39, None),
    (42.326, 3.23, (1.84666, 23.78)),
    (346.117, 0.4, None),
    (24.689, 3.11, (2.001, 29.13)),  # 5
    (55.765, 1.0, (1.6668, 33.05)),
    (14.112, 8.98, None),
    (-15.886, 1.2, (1.69895, 30.13)),
    (31.567, 7.04, (1.497, 81.61)),
    (-20.543, 1.4, None),  # 10
    (0.0, 1.0, None),  # 11: stop
    (87.111, 5.41, (2.001, 29.13)),
    (-35.861, 0.4, None),
    (35.014, 6.91, (1.64, 60.08)),
    (-28.217, 1.2, (1.84666, 23.78)),  # 15
    (127.412, 2.1, None),
    (61.8, 1.2, (1.6968, 55.53)),
    (22.454, 7.85, None),
    (41.243, 6.36, (1.497, 81.61)),
    (-18.974, 0.4, None),  # 20
    (27.365, 2.0, (1.84666, 23.78)),
    (22.95, 13.74, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.77095e-06, -3.61202e-08, 8.79759e-11, -5.37766e-13),
    17: (0.0, 7.47784e-06, -1.60739e-07, 3.61719e-10, 0.0),
    18: (0.0, 2.12764e-05, -1.70569e-07, 1.89648e-10, 4.41707e-13),
    20: (0.0, 3.68441e-05, -4.88703e-08, 2.31428e-10, 0.0),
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
