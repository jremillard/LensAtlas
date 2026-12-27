"""US11262530B2/example-4: miniature camera lens, 4 elements, 9.9 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 9.9 / 2.6
HALF_FIELD = 14.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (2.5308, 1.134, (1.544, 55.86)),
    (-2069.028, 0.0975, None),
    (0.0, 0.0047, None),  # 4: stop
    (17.3664, 0.439, (1.661, 20.37)),  # 5
    (4.5432, 1.3411, None),
    (4.6866, 0.3, (1.535, 55.66)),
    (2.503, 0.9396, None),
    (0.0, 0.4282, (1.661, 20.37)),
    (0.0, 0.1304, None),  # 10
    (2.9368, 0.3263, (1.535, 55.66)),
    (3.2383, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 3.3217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.107324e-04, 2.805118e-05, -4.668923e-04, 8.151119e-05, 0.0, 0.0, 0.0),
    3: (0.0, -7.557835e-03, 3.586297e-03, -2.452053e-04, -2.706636e-05, -3.373375e-06, 6.170776e-08, 0.0),
    5: (0.0, -1.848474e-02, 1.681657e-02, -4.109219e-03, 4.807371e-04, -5.734298e-05, 0.0, 0.0),
    6: (-6.08, -5.114836e-03, 2.319237e-02, -9.474571e-03, 3.843876e-03, -1.406831e-03, 2.416671e-04, -1.70504e-05),
    7: (0.0, -1.254475e-01, 1.006195e-01, -1.503095e-02, -2.213184e-02, 1.726926e-02, -5.044697e-03, 4.88743e-04),
    8: (0.0, -1.630424e-01, 1.333784e-01, -4.349255e-02, -2.453462e-03, 8.650524e-03, -2.11324e-03, 0.0),
    9: (0.0, -6.627008e-02, 1.572419e-03, 5.137366e-02, -7.350033e-02, 4.442658e-02, -1.348266e-02, 1.716118e-03),
    10: (0.0, -2.146244e-01, 2.515114e-01, -1.804595e-01, 7.041214e-02, -1.508759e-02, 1.554788e-03, -3.255704e-05),
    11: (0.0, -3.996676e-01, 3.707728e-01, -2.364812e-01, 8.748925e-02, -1.784329e-02, 1.892217e-03, -8.35774e-05),
    12: (-9.0, -1.758609e-01, 1.183279e-01, -6.281345e-02, 2.075816e-02, -3.906984e-03, 3.668059e-04, -1.169629e-05),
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
