"""US11314053B2/embodiment-1: miniature camera lens, 6 elements, 3.785 mm, f/2.02. RayOptics
0.9.12.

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
EPD = 3.785 / 2.02
HALF_FIELD = 40.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.045, None),  # 1: stop
    (2.179, 0.41, (1.5449, 55.93)),
    (-48.377, 0.02, None),
    (92.381, 0.442, (1.5449, 55.93)),
    (-50.596, 0.204, None),  # 5
    (4.029, 0.215, (1.6713, 19.24)),
    (2.193, 0.279, None),
    (13.078, 0.315, (1.651, 21.51)),
    (8.447, 0.324, None),
    (-7.318, 0.616, (1.5449, 55.93)),  # 10
    (-1.159, 0.473, None),
    (-13.581, 0.452, (1.5449, 55.93)),
    (1.44, 0.762, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.015306, -5.0107e-02, -1.1688e-01, 7.2057e-02, 1.0029e-01, -5.8201e-01, 7.1845e-01, -2.7853e-01),
    3: (0.0, -3.9277e-02, -1.5367e-02, -3.4912e-02, 2.6533e-02, -3.1267e-03, 0.0, 0.0),
    4: (0.0, 7.7058e-02, 5.1828e-02, -8.8716e-03, 1.0068e-02, 5.7554e-03, -2.3476e-02, 1.2023e-02),
    5: (0.0, 1.6834e-02, -2.5342e-02, 2.1221e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.5037e-01, -1.6804e-02, 9.2854e-03, 1.1144e-02, 1.3768e-02, 2.3287e-02, -2.711e-02),
    7: (-10.158, -5.7771e-03, -3.1459e-02, 3.5149e-02, 1.8366e-03, 1.9528e-03, 1.4313e-04, -1.4768e-03),
    8: (0.0, -1.4585e-01, 9.4049e-02, 4.0996e-03, -2.731e-02, -1.1007e-02, 1.7755e-02, -3.9572e-03),
    9: (0.0, -1.6033e-01, 4.6297e-02, 5.4223e-03, -5.0564e-03, -4.2915e-03, 1.006e-03, 1.014e-03),
    10: (-77.774, -5.343e-02, -3.3405e-02, 1.8753e-02, -2.4942e-04, -3.9191e-03, -1.9723e-04, 6.3945e-04),
    11: (-3.4226, -5.6114e-02, 2.0974e-02, -2.2112e-03, -1.2657e-03, 5.3773e-04, 3.5823e-04, -1.3872e-04),
    12: (0.0, -3.5418e-02, 8.2017e-03, -6.581e-04, 3.077e-05, -1.3167e-06, -1.006e-07, 1.4104e-08),
    13: (-7.5053, -3.2078e-02, 5.692e-03, -7.8135e-04, 3.6277e-05, -3.3278e-07, -7.8531e-08, 1.3663e-08),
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
