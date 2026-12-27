"""US9753250B2/example-17: wide-angle lens, 12 elements, 20.5 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 20.5 / 1.45
HALF_FIELD = 49.545

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.651, 2.0, (1.48749, 70.23)),  # 1
    (29.547, 13.23, None),
    (56.652, 1.5, (1.497, 81.54)),
    (25.457, 11.44, None),
    (89.364, 1.5, (1.48749, 70.23)),  # 5
    (27.701, 12.2, None),
    (45.381, 6.72, (2.00069, 25.46)),
    (798.602, 0.38, None),
    (33.378, 1.5, (1.56732, 42.82)),
    (22.872, 12.4, None),  # 10
    (-143.899, 1.5, (1.85478, 24.8)),
    (26.755, 9.14, (1.72916, 54.68)),
    (-149.601, 0.4, None),
    (42.948, 8.7, (1.72903, 54.04)),
    (-40.061, 1.0, None),  # 15
    (0.0, 4.0, None),  # 16: stop
    (301.783, 1.5, (1.58313, 59.38)),
    (27.28, 10.32, None),
    (32.922, 10.25, (1.497, 81.54)),
    (-39.399, 0.2, None),  # 20
    (1680.878, 3.48, (1.854, 40.39)),
    (-46.112, 0.37, None),
    (-133.197, 1.5, (1.59551, 39.24)),
    (25.745, 19.28, None),
    (0.0, 2.5, (1.51633, 64.14)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -1.48852e-06, -1.48302e-10, -7.78295e-12),
    14: (0.0, -4.38811e-06, -1.43032e-09, 2.29471e-12),
    15: (0.0, 4.14389e-06, -3.51908e-09, 0.0),
    17: (0.0, 7.20975e-06, -3.28236e-08, 0.0),
    18: (0.0, 1.04325e-05, -2.88415e-08, -3.22816e-11),
    21: (0.0, -1.49416e-05, 2.5764e-09, -1.64152e-11),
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
