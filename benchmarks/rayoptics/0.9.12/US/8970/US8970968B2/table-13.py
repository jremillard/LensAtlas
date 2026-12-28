"""US8970968B2/table-13: camera lens, 8 elements, 8.5 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 8.5 / 1.9
HALF_FIELD = 30.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (44.123, 0.8, (1.6968, 55.5)),  # 1
    (5.948, 2.538, None),
    (-16.881, 0.8, (1.59551, 39.2)),
    (8.29, 4.343, (1.883, 40.8)),
    (-23.576, 0.1, None),  # 5
    (8.55, 2.294, (1.7725, 49.6)),
    (-14.546, 0.8, (1.59551, 39.2)),
    (47.953, 1.747, None),
    (0.0, 1.891, None),  # 9: stop
    (-7.882, 0.817, (1.76182, 26.6)),  # 10
    (6.3, 3.18, (1.75501, 51.2)),
    (-20.513, 1.271, None),
    (15.599, 2.109, (1.8061, 40.7)),
    (-22.666, 3.94, None),
    (0.0, 0.55, (1.5168, 64.2)),  # 15
    (0.0, 2.02, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.530898, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 2.481e-04, 2.089e-05, -1.062e-07),
    13: (0.0, -3.323e-04, 5.321e-06, 1.007e-07),
    14: (0.0, -1.224e-04, -4.211e-06, 2.702e-07),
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
