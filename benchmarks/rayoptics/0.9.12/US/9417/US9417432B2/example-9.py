"""US9417432B2/example-9: miniature camera lens, 5 elements, 4.564 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 4.564 / 2.04
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.35, None),  # 1: stop
    (1.984, 0.66, (1.5438, 55.57)),
    (-26.272, 0.064, None),
    (4.609, 0.2, (1.6349, 23.97)),
    (1.854, 0.533, None),  # 5
    (17.177, 0.842, (1.5348, 55.66)),
    (-14.223, 0.533, None),
    (100.0, 0.509, (1.5348, 55.66)),
    (-2.431, 0.651, None),
    (-16.367, 0.5, (1.5348, 55.66)),  # 10
    (1.8, 0.32, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.532, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 9.373e-03, -9.14e-03, 1.778e-02, -8.929e-03, 2.285e-03, 0.0, 0.0),
    3: (0.0, 2.497e-02, 2.119e-02, -1.839e-02, -6.421e-04, 1.041e-03, 0.0, 0.0),
    4: (0.0, -1.037e-01, 1.643e-01, -1.476e-01, 5.17e-02, -7.764e-03, 0.0, 0.0),
    5: (0.0, -1.312e-01, 1.696e-01, -1.285e-01, 4.25e-02, -2.368e-03, 0.0, 0.0),
    6: (0.0, -4.321e-02, 2.798e-02, -2.11e-02, 1.253e-02, -2.199e-03, 0.0, 0.0),
    7: (0.0, -3.338e-02, -2.933e-02, 2.487e-02, -1.085e-02, 2.199e-03, 0.0, 0.0),
    8: (0.0, 4.173e-02, -4.588e-02, 1.638e-02, -4.309e-03, 5.012e-04, 0.0, 0.0),
    9: (-5.419, 5.114e-02, -3.014e-02, 7.383e-03, -4.408e-04, -7.65e-05, 8.375e-06, 0.0),
    10: (0.0, -1e-01, 1.388e-02, 5.371e-03, -1.929e-03, 2.569e-04, -1.628e-05, 4.087e-07),
    11: (-6.142, -6.715e-02, 2.141e-02, -4.918e-03, 7.725e-04, -8.051e-05, 4.862e-06, -1.24e-07),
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
