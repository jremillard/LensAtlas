"""US10698183B2/table-11: wide-angle lens, 7 elements, 5.002 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.002 / 1.46
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.838, 1.912, (1.77377, 47.2)),  # 1
    (2.84, 2.778, None),
    (-5.571, 2.187, (1.90366, 31.3)),
    (-7.308, -0.351, None),
    (0.0, 2.03, None),  # 5: stop
    (91.273, 4.003, (1.90366, 31.3)),
    (-14.914, 0.19, None),
    (0.0, 0.589, None),
    (9.249, 4.003, (1.4971, 81.6)),
    (-9.98, 0.105, None),  # 10
    (-35.039, 0.745, (1.84666, 23.8)),
    (7.991, 3.758, (1.4971, 81.6)),
    (-11.483, -0.696, None),
    (0.0, 1.122, None),
    (10.06, 3.166, (1.55332, 71.7)),  # 15
    (16.231, 3.866, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.018, -2.41654e-03, -4.19297e-06, 2.47966e-06, -8.14826e-08, 8.41214e-10),
    2: (-0.6817, -3.41489e-03, 3.30237e-05, 1.46356e-05, -1.69091e-06, 1.50548e-07),
    9: (0.0, -1.50411e-04, -6.08936e-06, 1.26111e-06, -6.35974e-08, 1.35085e-09),
    10: (0.0, 2.41967e-04, 1.34168e-05, 3.97623e-07, -3.37226e-08, 9.3253e-10),
    15: (0.0, -1.03359e-03, 1.8363e-05, -9.59413e-07, 3.60112e-08, -3.09546e-10),
    16: (0.0, -1.91771e-03, 3.87362e-05, -1.14759e-06, 3.88443e-08, -2.75049e-10),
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
