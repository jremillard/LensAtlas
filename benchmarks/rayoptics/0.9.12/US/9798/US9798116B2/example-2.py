"""US9798116B2/example-2: miniature camera lens, 5 elements, 4.17 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.17 / 2.2
HALF_FIELD = 36.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.213, None),  # 1: stop
    (2.014, 0.514, (1.544, 55.57)),
    (-37.346, 0.085, None),
    (2.559, 0.22, (1.639, 23.23)),
    (1.583, 0.126, None),  # 5
    (0.0, 0.228, (1.535, 55.66)),
    (0.0, 0.334, None),
    (88.859, 0.367, (1.544, 55.57)),
    (-2.873, 0.38, None),
    (-0.837, 0.339, (1.639, 23.23)),  # 10
    (-1.177, 0.135, None),
    (2.208, 1.135, (1.544, 55.57)),
    (1.813, 0.54, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.546, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.708e-03, 2.061e-02, -5.672e-02, -5.036e-03, 9.875e-02, -7.472e-02, 0.0),
    3: (0.0, -7.268e-02, 1.205e-01, -9.474e-02, -1.517e-02, 5.516e-02, -4.466e-02, 0.0),
    4: (-29.37, -1.446e-01, 8.857e-02, 4.803e-02, -1.294e-01, 8.495e-03, 1.541e-02, 0.0),
    5: (-9.649, -5.982e-02, -2.712e-02, 1.415e-01, -2.241e-01, 1.327e-01, -2.451e-02, 0.0),
    6: (0.0, -9.294e-03, 2.627e-02, 3.476e-02, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.454e-02, 4.235e-02, 2.168e-02, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.185e-01, -4.313e-02, 3.789e-02, -2.964e-02, 2.574e-02, 7.214e-02, -4.822e-02),
    9: (4.243, -2.503e-02, -6.12e-02, 2.366e-02, 4.859e-02, 2.543e-03, -1.847e-03, 0.0),
    10: (-3.919, -5.027e-02, -1.626e-02, 1.052e-01, -4.351e-02, -4.569e-03, 2.486e-03, -3.554e-04),
    11: (-0.7832, 1.336e-01, -4.001e-02, 2.059e-02, 8.561e-03, -3.125e-03, -2.519e-03, 7.539e-04),
    12: (-20.14, -1.277e-01, 6.972e-02, -4.182e-02, 2.102e-02, -5.891e-03, 8.238e-04, -4.561e-05),
    13: (-8.448, -5.264e-02, 2.013e-02, -7.766e-03, 2.154e-03, -3.836e-04, 3.835e-05, -1.599e-06),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
