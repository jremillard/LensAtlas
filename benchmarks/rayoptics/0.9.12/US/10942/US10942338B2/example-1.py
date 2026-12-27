"""US10942338B2/example-1: wide-angle lens, 5 elements, 1.88 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 1.88 / 2.3
HALF_FIELD = 55.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2568, (1.535, 55.66)),  # 1
    (4.5177, 0.4798, None),
    (0.0, 0.0632, None),  # 3: stop
    (0.0, 0.5958, (1.544, 55.86)),
    (-1.2084, 0.0674, None),  # 5
    (3.3206, 0.2361, (1.661, 20.37)),
    (1.8521, 0.2516, None),
    (-3.3911, 0.8345, (1.535, 55.66)),
    (-0.6513, 0.1591, None),
    (2.5945, 0.4123, (1.661, 20.37)),  # 10
    (0.6913, 0.2932, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5853, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.075078e-01, -3.210729e-01, 2.379824e-01, -5.795117e-02, -6.401284e-02, 2.631158e-02, 0.0),
    2: (0.0, 5.527307e-01, 2.472758e-01, -2.801227e+00, 8.43232e+00, -1.189825e+01, 6.288743e+00, 0.0),
    4: (0.0, -1.281723e-01, -2.970712e-01, 3.628194e-01, -4.983293e+00, -1.75509e-11, 0.0, 0.0),
    5: (0.0, -3.502152e-02, -4.296651e-01, 1.94449e+00, -7.486488e+00, 1.335492e+01, -1.773782e+01, 9.567404e+00),
    6: (0.0, -2.474628e-01, -1.491982e-01, 9.354364e-01, -2.442315e+00, 2.869132e+00, -1.633924e+00, 0.0),
    7: (0.0, -2.197102e-01, 4.638156e-02, 3.133876e-03, -8.981735e-02, 2.592506e-02, -9.325691e-03, 0.0),
    8: (0.0, 2.04024e-01, -2.913462e-02, -2.178116e-02, -1.379789e-03, -3.151513e-03, 9.701339e-03, -1.465593e-03),
    9: (-2.987321, -1.340013e-01, 5.507618e-02, 3.224398e-02, 2.31133e-02, -1.08024e-03, -3.024153e-03, -1.51994e-03),
    10: (0.0, -2.087611e-01, -8.908683e-03, 8.97563e-03, -2.940599e-03, -2.07412e-03, 6.2009e-04, 3.987836e-04),
    11: (-5.217331, -9.601694e-02, 1.977222e-02, -1.723209e-03, -5.408552e-04, 5.35048e-05, 4.044158e-06, 9.798293e-07),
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
