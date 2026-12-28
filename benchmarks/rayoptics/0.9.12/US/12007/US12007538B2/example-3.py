"""US12007538B2/example-3: camera lens, 14 elements, 34.99 mm, f/1.42. RayOptics 0.9.12.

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
EPD = 34.99 / 1.42
HALF_FIELD = 31.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (127.381, 1.8, (1.59655, 63.7)),  # 1
    (27.966, 5.93, None),
    (71.846, 8.57, (2.0009, 28.4)),
    (-99.476, 1.5, (1.62153, 27.8)),
    (100.6, 5.0, None),  # 5
    (-80.0, 1.5, (1.59042, 30.5)),
    (116.123, 5.0, None),
    (98.356, 5.0, (1.77416, 46)),
    (-163.549, 5.0, None),
    (-38.279, 2.0, (1.61159, 28.8)),  # 10
    (50.205, 8.66, (1.7295, 54.6)),
    (-48.242, 5.0, None),
    (0.0, 1.5, None),  # 13: stop
    (31.021, 7.98, (1.72916, 54.7)),
    (-433.173, 0.1, None),  # 15
    (50.169, 4.54, (1.95906, 17.5)),
    (-287.517, 1.5, (1.86334, 23.8)),
    (29.408, 11.8, None),
    (-23.235, 1.5, (1.70634, 23.1)),
    (-218.967, 0.1, None),  # 20
    (117.247, 6.46, (1.82583, 39.7)),
    (-24.94, 2.0, None),
    (-45.009, 4.9, (1.44171, 87.9)),
    (-23.041, 0.33, None),
    (-35.162, 1.5, (2.001, 29.1)),  # 25
    (-200.0, 12.45, None),
    (0.0, 1.6, (1.51633, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 2.20851e-06, 4.36996e-11, 1.89636e-12, -1.14969e-14),
    18: (0.0, 1.04852e-05, 1.54221e-08, 1.42616e-10, 0.0),
    21: (0.0, -3.13712e-06, 2.68864e-08, 0.0, 0.0),
    22: (0.0, 1.33639e-05, 3.62501e-09, 9.04413e-11, 0.0),
    25: (0.906819, -7.09774e-06, -4.38224e-09, -6.51962e-11, 0.0),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
