"""US11402608B2/table-22: camera lens, 11 elements, 83.33 mm, f/1.47. RayOptics 0.9.12.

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
EPD = 83.33 / 1.47
HALF_FIELD = 14.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-139.88, 3.0, (1.6134, 44.3)),  # 1
    (112.158, 1.58, None),
    (116.552, 7.98, (1.43875, 95)),
    (-8383.964, 0.61, None),
    (223.014, 5.02, (1.91082, 35.2)),  # 5
    (1115.178, 0.5, None),
    (97.484, 10.53, (1.43875, 95)),
    (-278.224, 24.35, None),
    (50.692, 8.37, (1.8707, 40.7)),
    (111.676, 0.3, None),  # 10
    (35.422, 11.49, (1.43875, 95)),
    (218.664, 1.1, None),
    (255.875, 2.21, (1.673, 38.3)),
    (22.738, 8.94, None),
    (0.0, 5.75, None),  # 15: stop
    (-37.151, 1.3, (1.64769, 33.8)),
    (29.471, 13.1, (1.8707, 40.7)),
    (-48.561, 2.0, (1.5927, 35.3)),
    (-141.966, 0.25, None),
    (272.103, 3.91, (1.7645, 49.1)),  # 20
    (-88.917, 37.97, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 0.518971, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, -1.04e-06, -4.528e-09, 5.251e-13, 7.851e-15, -1.355e-17),
    21: (0.0, 1.38e-06, -4.736e-09, 6.78e-12, 9.913e-16, 0.0),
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
