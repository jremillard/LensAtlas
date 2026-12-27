"""US11209617B1/embodiment-2: miniature camera lens, 6 elements, 5.461 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.461 / 1.9
HALF_FIELD = 39.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.573, None),  # 1: stop
    (1.975, 0.84, (1.5444, 55.82)),
    (10.252, 0.131, None),
    (10.482, 0.277, (1.67, 19.39)),
    (3.841, 0.404, None),  # 5
    (10.535, 0.4, (1.5346, 55.69)),
    (8.313, 0.174, None),
    (8.808, 0.4, (1.5661, 37.71)),
    (21.244, 0.355, None),
    (53.944, 1.37, (1.5444, 55.82)),  # 10
    (-2.958, 0.555, None),
    (-3.825, 0.6, (1.5346, 55.69)),
    (3.529, 0.46, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.321, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.77539, 1.0074e-02, 2.0143e-02, -3.9001e-02, 5.4036e-02, -4.9204e-02, 3.0265e-02, -1.2147e-02, 2.8697e-03, -3.0539e-04),
    3: (0.0, -3.2177e-02, 8.2041e-02, -1.7629e-01, 2.7022e-01, -2.7213e-01, 1.7556e-01, -7.0047e-02, 1.5749e-02, -1.5321e-03),
    4: (0.0, -3.9093e-02, 9.5813e-02, -1.6581e-01, 2.6531e-01, -2.9564e-01, 2.1194e-01, -9.2665e-02, 2.2437e-02, -2.302e-03),
    5: (0.0, -2.2076e-02, 1.2874e-01, -3.2668e-01, 6.9349e-01, -9.5934e-01, 8.5741e-01, -4.7606e-01, 1.4997e-01, -2.0239e-02),
    6: (0.0, -7.1189e-02, 1.0981e-01, -3.0742e-01, 5.8972e-01, -7.4659e-01, 6.0007e-01, -2.8809e-01, 7.381e-02, -7.3471e-03),
    7: (0.0, -8.1296e-02, 3.1457e-02, 3.2294e-02, -9.9001e-02, 8.8631e-02, -2.9845e-02, -1.5337e-03, 3.2654e-03, -5.5185e-04),
    8: (0.0, -8.7175e-02, 1.9534e-02, 8.6281e-02, -1.6881e-01, 1.5558e-01, -7.9097e-02, 2.258e-02, -3.3892e-03, 2.0742e-04),
    9: (0.0, -6.0491e-02, -2.8203e-02, 1.1368e-01, -1.3755e-01, 9.6044e-02, -3.966e-02, 9.4999e-03, -1.2219e-03, 6.5369e-05),
    10: (0.0, -2.8891e-02, -1.0706e-02, 1.8809e-02, -1.3963e-02, 6.6351e-03, -1.8915e-03, 3.0782e-04, -2.6355e-05, 9.235e-07),
    11: (0.0, 1.5029e-02, -2.7786e-03, -8.6839e-03, 8.1767e-03, -3.3989e-03, 7.71e-04, -9.5892e-05, 5.9041e-06, -1.2864e-07),
    12: (-1.0, -4.3832e-02, 9.9149e-03, -1.4474e-02, 1.1616e-02, -4.5582e-03, 9.8527e-04, -1.2e-04, 7.7525e-06, -2.0747e-07),
    13: (-8.0842, -3.4076e-02, 6.9368e-03, -1.2607e-03, 2.3838e-04, -4.161e-05, 5.0523e-06, -3.7435e-07, 1.5209e-08, -2.5928e-10),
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
