"""US11402608B2/table-4: camera lens, 11 elements, 83.33 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 83.33 / 1.46
HALF_FIELD = 14.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-143.184, 3.0, (1.56732, 42.8)),  # 1
    (101.361, 1.53, None),
    (106.983, 8.95, (1.43875, 95)),
    (806.223, 2.83, None),
    (225.248, 4.81, (1.95375, 32.3)),  # 5
    (792.108, 0.5, None),
    (96.169, 10.83, (1.43875, 95)),
    (-270.74, 23.6, None),
    (50.974, 7.99, (1.883, 40.8)),
    (112.036, 0.3, None),  # 10
    (35.626, 11.15, (1.43875, 95)),
    (227.304, 1.13, None),
    (268.804, 3.12, (1.673, 38.3)),
    (22.716, 9.42, None),
    (0.0, 5.7, None),  # 15: stop
    (-38.353, 1.3, (1.64769, 33.8)),
    (32.259, 13.18, (1.883, 40.8)),
    (-60.377, 2.0, (1.5927, 35.3)),
    (-128.239, 0.39, None),
    (331.687, 4.04, (1.72903, 54)),  # 20
    (-78.431, 37.97, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 0.501102, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, -1.321e-06, -4.141e-09, 3.165e-12, 4.443e-15, -1.468e-17),
    21: (0.0, 8.709e-07, -5.206e-09, 1.132e-11, -9.868e-15, 0.0),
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
