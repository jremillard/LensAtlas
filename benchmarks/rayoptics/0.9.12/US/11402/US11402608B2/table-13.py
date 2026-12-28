"""US11402608B2/table-13: camera lens, 12 elements, 82.46 mm, f/1.46. RayOptics 0.9.12.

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
EPD = 82.46 / 1.46
HALF_FIELD = 14.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-197.073, 3.0, (1.60342, 38)),  # 1
    (122.435, 1.0, None),
    (99.047, 10.18, (1.497, 81.6)),
    (1864.707, 3.57, None),
    (204.358, 5.04, (1.90366, 31.3)),  # 5
    (545.192, 0.79, None),
    (109.638, 7.76, (1.497, 81.6)),
    (2171.489, 21.35, None),
    (46.114, 6.79, (1.883, 40.8)),
    (93.856, 0.3, None),  # 10
    (37.318, 10.61, (1.43875, 95)),
    (226.504, 0.83, None),
    (243.524, 2.5, (1.673, 38.3)),
    (22.574, 9.11, None),
    (0.0, 4.9, None),  # 15: stop
    (-41.781, 1.3, (1.673, 38.3)),
    (29.037, 8.96, (1.8919, 37.1)),
    (-74.538, 1.47, None),
    (-47.938, 1.3, (1.738, 32.3)),
    (34.791, 8.4, (1.83481, 42.7)),  # 20
    (-63.765, 0.25, None),
    (208.307, 3.62, (1.6968, 55.5)),
    (-138.388, 37.97, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 0.507758, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.01e-06, -7.022e-09, 7.043e-12, -5.523e-15, -4.109e-18),
    23: (0.0, 1.762e-06, -6.4e-09, 1.058e-11, -6.034e-15, 0.0),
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
