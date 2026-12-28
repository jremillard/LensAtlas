"""US8000035B2/table-1: camera lens, 11 elements, 24.7 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 24.7 / 1.44
HALF_FIELD = 41.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.18, 2.6, (1.804, 46.57)),  # 1
    (27.0, 6.23, None),
    (45.0, 2.3, (1.772499, 49.6)),
    (28.8, 6.75, None),
    (97.97, 1.6, (1.496999, 81.54)),  # 5
    (47.69, 7.4, None),
    (62.34, 6.1, (1.90366, 31.31)),
    (-167.37, 9.0, None),
    (-101.31, 1.2, (1.804, 46.57)),
    (83.83, 0.56, None),  # 10
    (37.28, 7.84, (1.816, 46.62)),
    (-44.22, 1.2, (1.784723, 25.68)),
    (-97.41, 9.4, None),
    (0.0, 7.3, None),  # 14: stop
    (-20.21, 1.2, (1.805181, 25.46)),  # 15
    (58.98, 8.0, (1.816, 46.62)),
    (-52.18, 1.91, None),
    (676.8, 6.57, (1.729157, 54.68)),
    (-32.13, 0.2, None),
    (-56.11, 4.21, (1.729157, 54.68)),  # 20
    (-32.58, 38.104323, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 1.494e-06, -4.0717e-09, 1.2349e-11, -2.3711e-14, 1.0852e-17),
    17: (0.0192, 1.5774e-05, 1.574e-08, -3.0658e-11, 0.0, 0.0),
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
