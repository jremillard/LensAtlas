"""US12800889B2/example-1: camera lens, 13 elements, 87.497 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 87.497 / 1.86
HALF_FIELD = 21.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.914, 6.995, (1.84666, 23.8)),  # 1
    (166.537, 0.2, None),
    (47.658, 7.58, (1.59319, 67.9)),
    (33336.213, 2.0, (1.84666, 23.8)),
    (30.363, 2.896, None),  # 5
    (40.058, 5.343, (1.59319, 67.9)),
    (165.681, 2.675, None),
    (362.425, 3.014, (1.945944, 18)),
    (-100.065, 1.1, (1.85, 27)),
    (62.769, 13.768, None),  # 10
    (0.0, 4.479, None),  # 11: stop
    (-39.802, 1.1, (1.72, 43.6)),
    (5040.621, 0.2, None),
    (65.807, 6.882, (1.6968, 55.5)),
    (-83.001, 7.355, None),  # 15
    (254.149, 7.21, (1.7725, 49.6)),
    (-39.577, 1.1, (1.84666, 23.8)),
    (-60.083, 16.479, None),
    (-412.223, 4.304, (1.84666, 23.8)),
    (-59.324, 1.6, (1.48749, 70.3)),  # 20
    (87.613, 8.473, None),
    (-37.483, 1.6, (1.834, 37.2)),
    (-96.128, 9.101276, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -4.16377e-06, 1.34984e-10, -2.63295e-12, 2.51738e-15),
    21: (0.0, -3.27383e-06, -4.18982e-09, 2.10935e-12, -1.03143e-14),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
