"""US9411130B2/embodiment-3: miniature camera lens, 6 elements, 7.507 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.507 / 1.88
HALF_FIELD = 33.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.128, 1.38, (1.53113, 55.75)),  # 1
    (-14.477, 0.1, None),
    (0.0, 0.05, None),  # 3: stop
    (7.568, 0.58, (1.65055, 21.53)),
    (2.818, 0.854, None),  # 5
    (-24.07, 0.76, (1.53113, 55.75)),
    (-17.372, 0.151, None),
    (13.363, 0.67, (1.65055, 21.53)),
    (14.44, 0.477, None),
    (-102.541, 1.28, (1.53113, 55.75)),  # 10
    (-1.821, 0.233, None),
    (-9.593, 0.58, (1.53113, 55.75)),
    (1.901, 0.587, None),
    (0.0, 0.8, (1.5168, 64.2)),
    (0.0, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.462e-04, 3.298e-05, 8.641e-06, 4.862e-06, 0.0),
    2: (0.0, 9.353e-03, -7.256e-04, -1.963e-05, 5.051e-06, 0.0),
    4: (0.0, -1.142e-02, 4.812e-03, -1.163e-03, 9.029e-05, 0.0),
    5: (0.0, -2.455e-02, 8.136e-03, -1.929e-03, 2.645e-04, 0.0),
    6: (0.0, -1.06e-02, -2.917e-04, 4.109e-06, 1.614e-04, 0.0),
    7: (0.0, -2.068e-02, 9.103e-04, 1.944e-04, 5.609e-05, 0.0),
    8: (0.0, -2.026e-02, 6.927e-04, 4.334e-04, -5.343e-05, 0.0),
    9: (0.0, -1.691e-02, 8.455e-04, 1.289e-04, -1.303e-05, 0.0),
    10: (0.0, -1.452e-02, 1.497e-03, -4.572e-05, -7.887e-07, 0.0),
    11: (-5.954, -1.065e-02, 3.008e-03, -2.247e-04, 5.126e-06, 0.0),
    12: (3.429, -1.03e-02, 1.918e-03, -1.02e-04, 1.966e-06, 0.0),
    13: (-9.084, -1.201e-02, 1.15e-03, -8.47e-05, 3.014e-06, -3.98e-08),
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
