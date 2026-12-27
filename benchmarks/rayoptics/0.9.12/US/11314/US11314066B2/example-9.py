"""US11314066B2/example-9: camera lens, 17 elements, 24.8 mm, f/3.69. RayOptics 0.9.12.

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
EPD = 24.8 / 3.69
HALF_FIELD = 42.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3442.9453, 2.0, (2.001, 29.12)),  # 1
    (67.9723, 9.758, (1.59319, 67.9)),
    (-152.3923, 0.2, None),
    (58.4962, 5.618, (1.816, 46.59)),
    (401.1678, 2.0, None),  # 5
    (-290.9507, 1.4, (1.883, 40.66)),
    (23.95, 5.968, None),
    (-85.0139, 1.2, (1.83481, 42.73)),
    (-120.7468, 5.617, (1.84666, 23.8)),
    (-22.1853, 1.2, (1.816, 46.59)),  # 10
    (-285.7763, 40.184, None),
    (0.0, 0.2, None),  # 12: stop
    (43.7782, 3.108, (1.6968, 55.52)),
    (471.1855, 0.2, None),
    (32.7556, 1.0, (1.83481, 42.73)),  # 15
    (21.7787, 4.328, (1.59319, 67.9)),
    (90.7958, 0.2, None),
    (34.8267, 4.022, (1.58144, 40.98)),
    (-155.1147, 2.003, None),
    (-30.217, 1.817, (1.902, 25.26)),  # 20
    (-25.8045, 0.2, None),
    (-168.2619, 1.0, (1.90366, 31.27)),
    (32.2596, 10.844, None),
    (38.3747, 4.859, (1.497, 81.73)),
    (-32.437, 1.0, (2.00069, 25.46)),  # 25
    (-70.7616, 15.034, None),
    (-63.4136, 3.063, (1.56732, 42.58)),
    (-25.4716, 9.603, None),
    (-40.3736, 1.5, (1.816, 46.59)),
    (223.1585, 13.254055, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.1299e-06, -1.48448e-09, 2.59485e-12, -2.03608e-15),
    20: (0.0, -1.25538e-05, 2.12431e-08, -1.3533e-10, 4.53472e-13),
    28: (0.0, 2.57266e-05, 5.03605e-08, -2.10329e-10, 3.9869e-13),
    29: (0.0, 1.2311e-05, 2.00664e-08, -1.99371e-10, 2.96093e-13),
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
