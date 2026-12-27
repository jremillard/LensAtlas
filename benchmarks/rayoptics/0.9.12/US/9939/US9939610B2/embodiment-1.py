"""US9939610B2/embodiment-1: wide-angle lens, 5 elements, 1.949 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.949 / 2.06
HALF_FIELD = 72.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (117.2702, 0.8, (1.5168, 64.2)),  # 1
    (8.122, 0.83, None),
    (204.6956, 0.7, (1.5336, 56.2)),
    (1.3171, 1.1919, None),
    (6.2727, 2.1389, (1.71736, 29.5)),  # 5
    (-4.7602, 0.05, None),
    (0.0, 0.1, None),  # 7: stop
    (3.1683, 0.7964, (1.6345, 23.9)),
    (0.8416, 2.6267, (1.5336, 56.2)),
    (-2.499, 2.6415, None),  # 10
    (0.0, 0.3, (1.5168, 64.1)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (1000.0, -8.26736e-03, 6.3036e-04, -2.0038e-05, 0.0, 0.0),
    4: (-0.602742, -1.11343e-02, -4.17757e-03, -4.28238e-04, 0.0, 0.0),
    8: (-4.50671, -4.38365e-03, 8.87783e-03, -6.35719e-03, 2.30638e-03, 0.0),
    9: (-0.795705, -1.17372e-01, -3.31253e-02, 6.06183e-02, -3.32809e-02, 6.06336e-03),
    10: (-4.02485, -9.61783e-03, 3.41167e-03, 3.86418e-04, -9.72353e-05, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
