"""US10203482B2/example-12: miniature camera lens, 6 elements, 3.87 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 3.87 / 2.25
HALF_FIELD = 38.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.255, None),  # 1: stop
    (1.447, 0.557, (1.5443, 55.86)),
    (6.293, 0.055, None),
    (5.636, 0.223, (1.6391, 23.25)),
    (2.454, 0.241, None),  # 5
    (4.045, 0.362, (1.5348, 55.66)),
    (9.717, 0.355, None),
    (-16.823, 0.32, (1.6391, 23.25)),
    (25.711, 0.184, None),
    (13.452, 0.489, (1.5348, 55.66)),  # 10
    (-1.432, 0.05, None),
    (-30.94, 0.55, (1.5348, 55.66)),
    (1.1, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.606, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -8.75e-03, 4.605e-02, -1.878e-01, 2.84e-01, -1.884e-01, 0.0, 0.0),
    3: (0.0, -3.062e-01, 7.417e-01, -8.623e-01, 3.14e-01, 0.0, 0.0, 0.0),
    4: (0.0, -4.555e-01, 1.293e+00, -1.558e+00, 7.43e-01, -4.688e-02, 0.0, 0.0),
    5: (0.0, -2.798e-01, 8.894e-01, -1.101e+00, 7.882e-01, -2.102e-01, 0.0, 0.0),
    6: (0.0, -2.211e-01, 2.468e-01, -3.714e-01, 5.053e-01, -2.183e-01, 0.0, 0.0),
    7: (0.0, -1.092e-01, -5.98e-02, 1.321e-01, -1.046e-01, 7.224e-02, 0.0, 0.0),
    8: (0.0, -9.725e-02, 3.995e-03, 4.139e-02, -1.37e-01, 1.425e-01, -5.615e-02, 0.0),
    9: (0.0, -2.071e-01, 2.604e-01, -4.239e-01, 4.792e-01, -3.007e-01, 9.644e-02, -1.25e-02),
    10: (0.0, 2.38e-03, -2.466e-02, -2.134e-02, 7.539e-03, 0.0, 0.0, 0.0),
    11: (-10.44, 9.63e-02, -2.211e-02, -1.53e-02, -6.348e-03, 1.069e-02, -3.459e-03, 3.517e-04),
    12: (0.0, -1.463e-01, 3.796e-02, 2.201e-02, -1.33e-02, 2.525e-03, -1.657e-04, -2.983e-07),
    13: (-7.726, -1.178e-01, 6.783e-02, -3.208e-02, 9.922e-03, -1.867e-03, 1.919e-04, -8.158e-06),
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
