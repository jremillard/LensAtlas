"""US11016274B2/embodiment-2: wide-angle lens, 13 elements, 16.4 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 16.4 / 1.45
HALF_FIELD = 52.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (949.422, 2.32, (1.58913, 61.1)),  # 1
    (28.202, 12.57, None),
    (66.821, 1.88, (1.7645, 49.1)),
    (21.139, 14.08, None),
    (193.044, 1.55, (1.8081, 22.8)),  # 5
    (26.174, 6.66, (1.85025, 30.1)),
    (132.604, 0.64, None),
    (38.698, 6.39, (2.0033, 28.3)),
    (-165.948, 2.4, None),
    (277.202, 2.64, (1.90043, 37.4)),  # 10
    (-110.374, 1.5, (1.497, 81.5)),
    (21.598, 4.48, None),
    (2339.224, 1.48, (1.95375, 32.3)),
    (51.564, 0.2, None),
    (30.859, 7.9, (1.59522, 67.7)),  # 15
    (-42.891, 1.15, None),
    (0.0, 7.72, None),  # 17: stop
    (-43.169, 7.1, (1.497, 81.5)),
    (-15.131, 1.28, (1.95375, 32.3)),
    (-80.567, 0.19, None),  # 20
    (83.139, 8.98, (1.497, 81.5)),
    (-25.265, 0.2, None),
    (-340.464, 5.69, (1.6935, 53.2)),
    (-31.701, 38.5, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 4.24807e-04, -1.96445e-06, 8.90521e-07, -1.29088e-07, 4.93011e-09, 1.45979e-10, -1.80049e-11, 3.90012e-13, 1.36193e-14, -8.60266e-16, 1.51683e-17, -1.78441e-20, -2.53053e-21, 2.71561e-23),
    2: (0.0, 5.11759e-04, -3.75301e-05, 5.13386e-06, -4.41979e-07, 1.79877e-08, 4.26527e-10, -1.00668e-10, 5.25512e-12, -6.79196e-14, -5.36317e-15, 1.63184e-16, 8.48554e-18, -5.41991e-19, 8.82134e-21),
    3: (-69.4161, 0.0, -6.26156e-06, 0.0, 1.17907e-08, 0.0, -2.3361e-11, 0.0, 4.80682e-14, 0.0, -3.67496e-17, 0.0, 0.0, 0.0, 0.0),
    4: (-0.537619, 0.0, -1.88729e-05, 0.0, 6.82017e-08, 0.0, -4.68802e-11, 0.0, 2.09429e-13, 0.0, -3.87593e-16, 0.0, 0.0, 0.0, 0.0),
    8: (-20.0664, 2.07731e-05, 2.64725e-05, 6.13636e-06, -1.35074e-06, 4.31503e-08, 1.34098e-08, -1.77876e-09, 7.13576e-11, 2.45416e-12, -4.11611e-13, 2.37701e-14, -9.37868e-16, 2.55919e-17, -3.36774e-19),
    23: (226.396, 0.0, -1.45997e-05, 0.0, 4.59615e-08, 0.0, -4.06717e-10, 0.0, 1.89587e-12, 0.0, -5.25035e-15, 0.0, 7.76779e-18, 0.0, -4.87085e-21),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
