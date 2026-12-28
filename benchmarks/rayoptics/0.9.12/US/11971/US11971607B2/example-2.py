"""US11971607B2/example-2: camera lens, 16 elements, 34 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 34 / 1.45
HALF_FIELD = 32.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (305.56, 2.6, (1.58313, 59.4)),  # 1
    (26.693, 7.22, None),
    (111.981, 2.78, (2.001, 29.1)),
    (1598.387, 6.26, None),
    (-41.621, 1.7, (1.54072, 47.2)),  # 5
    (309.463, 0.77, None),
    (56.088, 10.76, (1.76385, 48.5)),
    (-43.941, 1.7, (1.85478, 24.8)),
    (-76.336, 7.05, None),
    (53.699, 2.92, (1.76385, 48.5)),  # 10
    (184.069, 0.15, None),
    (27.287, 3.94, (1.91082, 35.3)),
    (56.989, 1.4, (1.738, 32.3)),
    (19.071, 9.3, None),
    (0.0, 4.96, None),  # 15: stop
    (-25.785, 6.78, (1.497, 81.5)),
    (-15.125, 1.2, (1.72047, 34.7)),
    (-56.302, 0.2, None),
    (67.909, 10.53, (1.43875, 94.7)),
    (-28.975, 0.2, None),  # 20
    (299.811, 5.45, (1.85135, 40.1)),
    (-55.256, 1.2, None),
    (48.414, 6.49, (1.95375, 32.3)),
    (-211.5, 1.7, (1.738, 32.3)),
    (25.843, 6.03, None),  # 25
    (191.537, 8.12, (1.497, 81.5)),
    (-35.708, 1.6, (1.6134, 44.3)),
    (341.25, 12.96, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.71577e-06, -2.69024e-09, -2.3874e-12, -1.21757e-16, -1.60572e-19),
    21: (0.0, -6.07205e-06, 1.22182e-11, -5.33869e-12, 6.11074e-15, -1.22548e-17),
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
