"""US9753250B2/example-18: wide-angle lens, 12 elements, 20.5 mm, f/1.45. RayOptics 0.9.12.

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
HALF_FIELD = 49.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.016, 2.0, (1.48749, 70.23)),  # 1
    (31.712, 14.59, None),
    (58.19, 1.5, (1.497, 81.54)),
    (28.972, 11.9, None),
    (98.042, 1.5, (1.48749, 70.23)),  # 5
    (31.501, 13.79, None),
    (46.588, 6.65, (2.00069, 25.46)),
    (268.039, 1.07, None),
    (27.216, 1.5, (1.56732, 42.82)),
    (20.354, 17.6, None),  # 10
    (-112.436, 1.5, (1.85478, 24.8)),
    (30.64, 7.8, (1.72916, 54.68)),
    (-115.778, 0.2, None),
    (48.365, 7.66, (1.72903, 54.04)),
    (-43.179, 1.0, None),  # 15
    (0.0, 4.0, None),  # 16: stop
    (136.798, 1.5, (1.58313, 59.38)),
    (32.451, 12.91, None),
    (-248.222, 4.0, (1.72903, 54.04)),
    (-40.931, 0.2, None),  # 20
    (86.409, 8.05, (1.72916, 54.68)),
    (-36.135, 0.2, None),
    (-127.225, 1.5, (1.59551, 39.24)),
    (26.982, 19.88, None),
    (0.0, 2.5, (1.51633, 64.14)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.40663e-06, 5.41445e-11, -5.70662e-12),
    14: (0.0, -3.8902e-06, -2.42494e-09, 1.93231e-12),
    15: (0.0, 2.93623e-06, -5.54643e-09, 0.0),
    17: (0.0, 4.46979e-06, -2.11402e-08, 0.0),
    18: (0.0, 8.5318e-06, -2.22481e-08, 9.41289e-13),
    19: (0.0, -6.99708e-06, 2.922e-09, -2.73585e-11),
    20: (0.0, 6.238e-06, 0.0, 0.0),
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
