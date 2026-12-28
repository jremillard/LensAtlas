"""US9389395B2/example-6: miniature camera lens, 4 elements, 2.69 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 2.69 / 2.3
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.09, None),  # 1: stop
    (1.654, 0.687, (1.5438, 55.57)),
    (-3.474, 0.016, None),
    (7.265, 0.19, (1.6349, 23.97)),
    (1.798, 0.449, None),  # 5
    (-2.705, 0.743, (1.5348, 55.66)),
    (-0.659, 0.016, None),
    (2.214, 0.384, (1.5348, 55.66)),
    (0.553, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.652, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.756e-02, -2.12e-02, -1.478e-01, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.587e-01, -5.257e-02, 5.446e-01, -5.691e-01, 0.0, 0.0, 0.0),
    4: (0.0, -2.207e-01, -4.325e-02, 9.343e-01, -7.138e-01, 0.0, 0.0, 0.0),
    5: (0.0, -5.637e-02, -8.342e-02, 4.008e-01, -1.919e-01, 0.0, 0.0, 0.0),
    6: (0.0, 1.287e-01, -3.77e-01, 5.127e-01, -2.442e-01, 0.0, 0.0, 0.0),
    7: (-4.39, -2.762e-01, 2.888e-01, -3.85e-01, 4.029e-01, -1.363e-01, 0.0, 0.0),
    8: (0.0, -4.111e-01, 1.268e-01, 8.174e-02, -7.91e-02, 2.482e-02, -2.983e-03, 4.761e-05),
    9: (-4.537, -1.893e-01, 1.134e-01, -5.001e-02, 1.392e-02, -2.08e-03, 6.238e-05, 1.332e-05),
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
