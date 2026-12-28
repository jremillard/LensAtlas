"""US11402608B2/table-28: camera lens, 12 elements, 83.33 mm, f/1.46. RayOptics 0.9.12.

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
HALF_FIELD = 14.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-166.238, 3.0, (1.51742, 52.4)),  # 1
    (159.56, 0.8, None),
    (116.386, 7.84, (1.43875, 95)),
    (669.523, 8.39, None),
    (248.804, 6.0, (1.497, 81.6)),  # 5
    (-4044.405, 0.5, None),
    (96.577, 8.97, (1.43875, 95)),
    (-2303.647, 24.01, None),
    (50.992, 6.4, (1.8707, 40.7)),
    (104.951, 0.3, None),  # 10
    (33.667, 11.4, (1.43875, 95)),
    (160.21, 1.44, None),
    (159.314, 2.0, (1.673, 38.2)),
    (22.145, 9.17, None),
    (0.0, 4.88, None),  # 15: stop
    (-41.308, 1.3, (1.673, 38.2)),
    (29.149, 8.95, (1.8919, 37.1)),
    (-65.075, 1.58, None),
    (-42.277, 1.3, (1.738, 32.3)),
    (37.625, 8.12, (1.83481, 42.7)),  # 20
    (-54.553, 0.25, None),
    (304.201, 3.09, (1.7432, 49.3)),
    (-192.349, 37.97, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 0.50317, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -9.606e-07, -5.537e-09, 4.655e-12, 5.584e-15),
    23: (0.0, 1.495e-06, -5.883e-09, 1.234e-11, 4.457e-16),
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
