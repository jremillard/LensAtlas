"""US11262563B2/example-1: camera lens, 8 elements, 23.689 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 23.689 / 2.06
HALF_FIELD = 31.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.98019, 0.59, (1.71736, 29.51)),  # 1
    (12.429, 2.67, (1.883, 39.22)),
    (64.17602, 1.57, None),
    (0.0, 5.88, None),  # 4: stop
    (-10.58606, 0.61, (1.69895, 30.05)),  # 5
    (42.295, 4.35, (1.7725, 49.61)),
    (-15.33039, 0.2, None),
    (34.72225, 5.0, (1.8078, 40.86)),
    (-33.47682, 1.1, None),
    (666.57127, 2.84, (1.51633, 64.06)),  # 10
    (135.03773, 5.86, None),
    (-15.17144, 0.74, (1.69895, 30.05)),
    (0.0, 0.1, None),
    (82.50113, 1.98, (1.883, 39.22)),
    (0.0, 3.504, None),  # 15
    (0.0, 1.3, (1.5168, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, -1.5217964e-04, 2.4706739e-04, -1.9986864e-04, 1.0534079e-04, -3.4430391e-05, 6.9668708e-06, -8.2587997e-07, 4.6910827e-08, -5.798158e-10, 2.2371123e-10, -6.8464232e-11, 7.0551541e-12, -3.2955028e-13, 6.0646736e-15, -3.1163867e-18, -7.1851751e-19, 1.1695193e-20, 1.864465e-21),
    9: (0.0, 4.6707088e-04, -1.0166693e-04, 3.6407193e-05, -1.3756074e-05, 5.1076177e-06, -1.2536522e-06, 1.9023164e-07, -1.558771e-08, 2.8140078e-10, 3.263645e-11, 5.0343516e-12, -1.2681241e-12, 8.7906193e-14, -2.0482602e-15, -4.9884016e-19, 5.273262e-19, -1.8316881e-19, 8.413898e-21),
    10: (0.0, 6.9988571e-04, -7.8490068e-05, -2.3476671e-05, 1.7123418e-05, -4.1267936e-06, 5.0213388e-07, -1.9486235e-09, -8.2542881e-09, 1.015163e-09, -3.1786078e-11, -2.6828331e-12, 1.9590923e-13, 6.6935119e-15, -8.573523e-16, -4.4918245e-18, 1.6151998e-18, 8.0183252e-20, -8.8086271e-21),
    11: (0.0, -2.3771611e-04, 1.7211189e-04, -4.3702546e-06, -1.5476285e-05, 5.28845e-06, -6.7258964e-07, 1.391751e-09, 1.0109269e-08, -1.2035642e-09, 5.9393956e-11, -3.9309708e-12, 6.5830604e-13, -5.2709876e-14, 1.1668344e-15, 2.1822742e-17, 3.534685e-19, 3.5695647e-19, -3.5705496e-20),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 15, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
