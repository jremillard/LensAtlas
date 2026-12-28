"""US12669702B2/example-1: camera lens, 15 elements, 24.36 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 24.36 / 1.44
HALF_FIELD = 41.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (268.127, 1.2, (1.618, 63.4)),  # 1
    (25.391, 10.49, None),
    (-27.729, 1.0, (1.497, 81.5)),
    (58.394, 2.18, None),
    (4572.062, 10.07, (1.72916, 54.7)),  # 5
    (-20.881, 1.2, (1.64769, 33.8)),
    (-52.141, 0.15, None),
    (93.762, 2.47, (2.0509, 26.9)),
    (-2255.545, 6.42, None),
    (50.628, 3.33, (1.497, 81.5)),  # 10
    (213.01, 1.0, None),
    (36.449, 7.37, (1.497, 81.5)),
    (-86.7, 0.15, None),
    (52.111, 1.3, (1.77047, 29.7)),
    (31.825, 4.8, None),  # 15
    (0.0, 6.41, None),  # 16: stop
    (-35.175, 5.46, (1.43875, 94.7)),
    (-15.761, 1.0, (1.72047, 34.7)),
    (-108.234, 0.15, None),
    (35.518, 7.83, (1.497, 81.5)),  # 20
    (-28.098, 0.15, None),
    (-10000.0, 3.72, (1.854, 40.4)),
    (-39.933, 1.0, None),
    (53.749, 1.0, (1.72047, 34.7)),
    (27.162, 6.72, None),  # 25
    (-29.555, 1.0, (1.5927, 35.3)),
    (35.766, 6.29, (2.001, 29.1)),
    (-255.727, 12.72, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -2.6316e-05, -2.8284e-08, -1.20483e-10, 7.73278e-13),
    23: (0.0, -5.94014e-06, -2.2533e-08, -2.39058e-11, 5.34837e-13),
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
