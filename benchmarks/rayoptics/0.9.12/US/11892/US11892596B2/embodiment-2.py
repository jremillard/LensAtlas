"""US11892596B2/embodiment-2: miniature camera lens, 7 elements, 8.8 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 8.8 / 2.2
HALF_FIELD = 24.125

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.7, None),  # 1: stop
    (2.918, 1.05, (1.5444, 55.82)),
    (-17.524, 0.488, None),
    (-9.146, 0.243, (1.67, 19.39)),
    (9.558, 0.436, None),  # 5
    (25.864, 0.36, (1.67, 19.39)),
    (-29.07, 0.7, None),
    (-27.052, 0.649, (1.5346, 55.7)),
    (-25.486, 0.438, None),
    (-11.072, 0.734, (1.5844, 28.22)),  # 10
    (-7.333, 0.215, None),
    (-7.284, 1.95, (1.5346, 55.7)),
    (-37.017, 0.418, None),
    (10.446, 0.6, (1.5346, 55.7)),
    (3.792, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.654, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.13159, 7.1159e-04, 4.2068e-05, -1.3925e-05, 7.4521e-06, -3.4963e-06, 5.9412e-07, -4.6334e-08, 1.7139e-09, -2.4462e-11),
    3: (-86.162, 3.8127e-03, -5.3684e-04, 1.0247e-04, -5.3408e-06, -6.1256e-06, 2.2333e-06, -3.3636e-07, 2.297e-08, -5.8104e-10),
    4: (-89.691, 6.1764e-04, 7.8046e-03, -3.3768e-03, 1.1099e-03, -2.6501e-04, 3.5719e-05, -1.9867e-06, 0.0, 0.0),
    5: (17.447, 2.0803e-03, 5.0629e-03, 6.2021e-04, -1.7426e-04, -5.2922e-04, 6.1039e-04, -2.8339e-04, 6.3475e-05, -5.6956e-06),
    6: (87.103, -1.678e-02, 2.3799e-03, 2.824e-03, -1.3174e-03, 4.1776e-04, -7.3302e-05, 4.6607e-06, 0.0, 0.0),
    7: (-3.3971, -1.0732e-02, 2.0177e-04, 2.6269e-03, -1.2532e-03, 3.8636e-04, -6.4121e-05, 3.5663e-06, 0.0, 0.0),
    8: (-90.0, -1.8532e-02, 2.7107e-03, 1.8315e-03, -8.9054e-04, 2.7885e-04, -4.4284e-05, 2.6911e-06, 0.0, 0.0),
    9: (72.996, -2.465e-02, -1.047e-03, 5.3744e-03, -3.445e-03, 1.3337e-03, -3.3948e-04, 5.2394e-05, -3.7998e-06, 0.0),
    10: (29.739, -1.3475e-02, -1.1653e-02, 8.4868e-03, -3.4737e-03, 3.299e-04, 2.0458e-04, -7.9491e-05, 9.0927e-06, 0.0),
    11: (-1.2377, 2.6069e-03, -2.2384e-02, 1.4595e-02, -5.3637e-03, 9.2197e-04, -3.2634e-06, -2.3553e-05, 3.0981e-06, -9.6555e-08),
    12: (-35.625, -1.2611e-02, -1.5972e-02, 1.039e-02, -3.168e-03, 2.497e-04, 1.147e-04, -3.4642e-05, 3.6085e-06, -1.3102e-07),
    13: (-100.0, -9.2909e-03, -2.1418e-03, 1.3596e-03, -3.9563e-04, 6.9951e-05, -7.2886e-06, 4.3168e-07, -1.3488e-08, 1.734e-10),
    14: (-0.48726, -4.6349e-02, 7.1205e-03, -1.3318e-04, -2.588e-04, 6.9153e-05, -8.6218e-06, 5.8374e-07, -2.0794e-08, 3.0686e-10),
    15: (-0.90886, -4.8207e-02, 1.0963e-02, -2.0756e-03, 2.9235e-04, -3.062e-05, 2.3599e-06, -1.2694e-07, 4.2404e-09, -6.5351e-11),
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
