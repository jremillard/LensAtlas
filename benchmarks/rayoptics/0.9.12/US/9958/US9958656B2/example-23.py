"""US9958656B2/example-23: wide-angle lens, 15 elements, 6.15 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 6.15 / 4
HALF_FIELD = 62.115

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.119, 2.0, (1.72916, 54.68)),  # 1
    (21.473, 5.55, None),
    (27.0, 2.0, (1.72916, 54.68)),
    (16.0, 5.05, None),
    (19.158, 2.0, (1.497, 81.54)),  # 5
    (8.094, 9.29, None),
    (-209.03, 1.2, (1.497, 81.61)),
    (14.558, 1.25, None),
    (17.547, 2.9, (2.00069, 25.46)),
    (30.0, 17.09, None),  # 10
    (27.294, 1.69, (1.83481, 42.71)),
    (205.914, 4.96, None),
    (0.0, 2.0, None),  # 13: stop
    (18.621, 1.6, (1.74, 28.3)),
    (35.746, 0.8, (1.883, 40.8)),  # 15
    (10.775, 2.74, (1.497, 81.54)),
    (-33.141, 1.28, None),
    (-12.171, 0.8, (1.883, 40.76)),
    (47.647, 2.39, (1.497, 81.54)),
    (-19.48, 0.2, None),  # 20
    (134.532, 4.44, (1.497, 81.54)),
    (-13.417, 0.2, None),
    (57.986, 3.43, (1.43875, 94.93)),
    (-38.09, 3.5, None),
    (-58.774, 1.0, (1.72903, 54.04)),  # 25
    (-340.638, 2.15, None),
    (64.337, 3.81, (1.59201, 67.02)),
    (-47.521, 14.29, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -6.46916e-06, -7.86901e-08, 0.0),
    6: (-0.892, -1.54378e-05, -2.33394e-07, -2.23616e-09),
    7: (0.0, -1.97928e-05, 1.28669e-07, -1.04555e-09),
    26: (0.0, 3.8389e-05, 0.0, 0.0),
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
