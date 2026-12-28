"""US11402608B2/table-16: camera lens, 12 elements, 83.42 mm, f/1.46. RayOptics 0.9.12.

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
EPD = 83.42 / 1.46
HALF_FIELD = 14.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-184.081, 3.0, (1.53172, 48.9)),  # 1
    (104.088, 1.0, None),
    (89.756, 12.0, (1.43875, 95)),
    (-1724.425, 1.27, None),
    (221.435, 6.5, (1.8042, 46.5)),  # 5
    (538.326, 0.5, None),
    (100.834, 8.73, (1.43875, 95)),
    (-2765.032, 22.45, None),
    (46.774, 6.38, (1.883, 40.8)),
    (87.489, 2.88, None),  # 10
    (37.043, 9.09, (1.497, 81.6)),
    (163.588, 1.08, None),
    (191.57, 2.5, (1.673, 38.3)),
    (22.779, 8.91, None),
    (0.0, 4.81, None),  # 15: stop
    (-42.372, 1.3, (1.673, 38.3)),
    (29.449, 9.45, (1.90043, 37.4)),
    (-76.395, 1.45, None),
    (-48.726, 1.3, (1.738, 32.3)),
    (35.168, 8.08, (1.83481, 42.7)),  # 20
    (-63.837, 0.25, None),
    (222.558, 3.27, (1.7725, 49.5)),
    (-177.978, 37.97, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 0.51805, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -6.615e-07, -7.014e-09, 6.562e-12, -3.779e-15, -8.162e-18),
    23: (0.0, 1.789e-06, -6.62e-09, 1.089e-11, -8.436e-15, 0.0),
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
