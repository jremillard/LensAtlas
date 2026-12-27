"""US9494773B2/embodiment-6: miniature camera lens, 5 elements, 3.822 mm, f/2.53. RayOptics 0.9.12.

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
EPD = 3.822 / 2.53
HALF_FIELD = 35.71

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.145, None),  # 1: stop
    (1.533, 0.55, (1.5251, 56.27)),
    (-5.177, 0.025, None),
    (48.409, 0.3, (1.6142, 25.58)),
    (2.251, 0.484, None),  # 5
    (-10.434, 0.431, (1.5251, 56.27)),
    (-3.504, 0.12, None),
    (-1.397, 0.347, (1.5251, 56.27)),
    (-1.558, 0.227, None),
    (2.373, 0.871, (1.5251, 56.27)),  # 10
    (1.406, 0.3, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.652, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.684, 3.047e-02, 1.551e-02, -4.998e-02, -6.136e-02, -6.908e-02, 0.0, 0.0),
    3: (13.96, 8.522e-02, -2.567e-01, 2.217e-01, -1.726e-01, -5.786e-02, 0.0, 0.0),
    4: (0.0, 3.763e-02, -2.761e-02, -1.429e-01, 2.928e-01, -1.442e-01, 0.0, 0.0),
    5: (1.954, -5.319e-02, 2.112e-01, -3.525e-01, 3.538e-01, -9.963e-02, 0.0, 0.0),
    6: (36.31, -1.312e-01, -3.502e-02, 1.689e-01, -7.447e-02, -3.928e-02, 1.025e-02, 0.0),
    7: (0.0, -4.673e-02, -5.638e-02, 1.171e-01, -3.44e-02, 4.136e-04, 5.085e-04, 0.0),
    8: (-7.396, 8.896e-02, -2.485e-02, -7.404e-02, 7.842e-02, -2.094e-02, -1.782e-04, 0.0),
    9: (-8.09, -6.682e-02, 1.501e-01, -1.643e-01, 8.83e-02, -1.837e-02, 4.846e-04, 0.0),
    10: (0.0, -2.552e-01, 6.431e-02, -4.729e-03, 3.142e-05, -6.341e-05, -1.386e-06, 0.0),
    11: (-2.923, -1.425e-01, 6.444e-02, -2.211e-02, 4.792e-03, -5.929e-04, 3.279e-05, -2.846e-07),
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
