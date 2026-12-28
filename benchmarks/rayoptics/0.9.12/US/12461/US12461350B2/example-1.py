"""US12461350B2/example-1: camera lens, 15 elements, 51.6 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 51.6 / 1.24
HALF_FIELD = 22.605

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.1599, 5.029, (2.001, 29.13)),  # 1
    (127.5151, 1.8, (1.55298, 55.07)),
    (35.1392, 14.189, None),
    (-56.1652, 1.8, (1.64769, 33.72)),
    (42.9009, 9.051, (1.67769, 52.63)),  # 5
    (-921.8234, 0.5, None),
    (74.0391, 9.365, (1.95375, 32.32)),
    (-92.6044, 0.5, None),
    (109.3348, 9.212, (1.59319, 67.9)),
    (-51.0511, 1.8, (1.64769, 33.72)),  # 10
    (61.7478, 5.999, None),
    (0.0, 12.335, None),  # 12: stop
    (-36.7001, 1.8, (1.673, 38.26)),
    (41.7922, 10.702, (1.59319, 67.9)),
    (-62.0087, 0.5, None),  # 15
    (118.0252, 5.854, (1.618, 63.34)),
    (-127.5221, 0.5, None),
    (65.5019, 8.116, (1.95375, 32.32)),
    (-76.2267, 0.5, None),
    (-316.849, 4.22, (1.59319, 67.9)),  # 20
    (-69.8142, 1.8, (1.6727, 32.18)),
    (38.0614, 4.442, None),
    (137.0773, 6.948, (2.001, 29.13)),
    (-54.5598, 10.0, (1.80301, 25.53)),
    (100.0, 17.51231, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.1111e-06, -1.42339e-10, -4.30718e-14, 5.6738e-17, 0.0),
    19: (0.0, 2.87062e-06, -1.16915e-09, 2.36505e-13, 1.6395e-16, 0.0),
    25: (0.0, 2.57845e-06, -1.13034e-10, 1.28943e-11, -2.8057e-14, 3.0303e-17),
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
