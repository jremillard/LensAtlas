"""US10416413B2/embodiment-3: miniature camera lens, 6 elements, 4.415 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.415 / 2.2
HALF_FIELD = 41.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (2.006, 0.49, (1.713, 53.87)),
    (7.579, 0.05, None),
    (7.893, 0.278, (1.6448, 22.44)),
    (3.413, 0.351, None),  # 5
    (-49.93, 0.591, (1.5439, 55.95)),
    (-5.918, 0.268, None),
    (-8.807, 0.305, (2.1021, 16.77)),
    (-16.448, 0.467, None),
    (3.738, 0.673, (1.5352, 56.12)),  # 10
    (-27.891, 0.736, None),
    (-1.413, 0.251, (1.5352, 56.12)),
    (-8.179, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.6794, -1.0173e-03, -6.1122e-03, -2.5519e-02, 3.4775e-03, -1.0097e-02, 8.312e-03, -7.0846e-03),
    3: (6.4257, -1.2772e-01, 8.5956e-02, -3.594e-02, -3.1629e-02, 1.0664e-02, 3.645e-03, -2.4118e-03),
    4: (30.8, -1.4297e-01, 1.9521e-01, -5.9601e-02, -3.1484e-02, 1.0514e-02, 1.5455e-02, -8.3346e-03),
    5: (6.2902, -3.121e-02, 6.3607e-02, -2.2128e-02, 1.9208e-02, -3.9394e-02, 3.6821e-02, -1.0171e-02),
    6: (0.0, -7.1541e-02, -1.7399e-02, -1.9657e-02, -9.2735e-03, 4.8389e-02, -9.5251e-03, 7.8035e-03),
    7: (-35.804, -8.3203e-02, -1.9959e-02, 1.4746e-02, 1.0024e-02, -1.2616e-02, 9.2646e-03, -5.0341e-04),
    8: (-270.6, -1.2082e-01, 8.1065e-02, -1.3819e-02, -1.6601e-03, 1.8409e-03, -1.2857e-03, 2.6495e-04),
    9: (-193.81, -1.0016e-01, 5.7778e-02, -2.5551e-03, -2.37e-03, -3.544e-04, 1.1394e-04, 8.6912e-06),
    10: (-2.5526, -7.6819e-02, -2.1151e-03, 2.8537e-03, -1.5432e-03, 6.0349e-04, -1.315e-04, -9.8769e-06),
    11: (0.0, 1.3414e-02, -2.701e-02, 9.244e-03, -1.6095e-03, 1.6078e-04, -1.6614e-05, 1.2146e-06),
    12: (-1.8047, 2.2191e-02, -1.5811e-02, 5.8205e-03, -9.8946e-04, 8.9717e-05, -4.2293e-06, 8.2295e-08),
    13: (-11.497, 5.8982e-03, -8.1577e-03, 2.6513e-03, -5.1177e-04, 5.2692e-05, -2.6632e-06, 5.9085e-08),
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
