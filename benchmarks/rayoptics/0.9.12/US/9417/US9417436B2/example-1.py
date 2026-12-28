"""US9417436B2/example-1: camera lens, 13 elements, 35.47 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 35.47 / 1.45
HALF_FIELD = 31.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.581, 3.67, (1.58313, 59.4)),  # 1
    (25.696, 13.7, None),
    (-102.612, 1.93, (1.48749, 70.2)),
    (46.007, 2.24, None),
    (72.682, 7.07, (1.91082, 35.3)),  # 5
    (-93.316, 3.65, None),
    (-47.186, 1.84, (1.6727, 32.1)),
    (92.285, 3.38, None),
    (95.078, 4.11, (1.755, 52.3)),
    (-703.628, 0.2, None),  # 10
    (79.989, 8.34, (1.497, 81.5)),
    (-51.26, 7.78, None),
    (46.086, 5.51, (1.91082, 35.3)),
    (3926.015, 1.51, None),
    (174.984, 4.9, (1.497, 81.5)),  # 15
    (-60.342, 1.56, (1.65412, 39.7)),
    (30.716, 5.98, None),
    (0.0, 6.96, None),  # 18: stop
    (-23.207, 1.86, (1.7552, 27.5)),
    (687.472, 3.48, (1.59522, 67.7)),  # 20
    (-75.684, 0.28, None),
    (83.032, 7.12, (1.59522, 67.7)),
    (-36.627, 0.52, None),
    (-165.342, 4.42, (1.854, 40.4)),
    (-43.794, 39.360242, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.23353e-06, -5.77048e-09, 1.2027e-11, -2.89347e-14, 1.81064e-17),
    24: (0.0, -6.59372e-06, -5.86159e-10, -3.77096e-12, -2.14714e-15, 6.22348e-18),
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
