"""US9223119B2/example-1: camera lens, 13 elements, 18.5 mm, f/3.35. RayOptics 0.9.12.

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
EPD = 18.5 / 3.35
HALF_FIELD = 36.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.021, 1.6, (1.90366, 31.3)),  # 1
    (16.547, 0.05, (1.58306, 30.2)),
    (15.35, 8.75, None),
    (-767.469, 1.2, (1.60311, 60.6)),
    (39.369, 0.5, None),  # 5
    (26.962, 4.5, (1.84666, 23.9)),
    (92.015, 35.92, None),
    (15.398, 1.5, (1.48749, 70.2)),
    (25.036, 3.5, None),
    (30.259, 2.5, (1.58313, 59.4)),  # 10
    (-384.617, 1.0, None),
    (936.559, 1.0, (1.8061, 33.3)),
    (13.831, 4.5, (1.6898, 62.7)),
    (-18.019, 0.5, None),
    (0.0, 2.6, None),  # 15: stop
    (47.057, 2.5, (1.84666, 23.9)),
    (-20.785, 1.0, (1.86482, 45.2)),
    (12.673, 2.09, None),
    (82.421, 1.5, (1.52996, 55.8)),
    (132.64, 0.5, None),  # 20
    (-59.172, 1.0, (1.69198, 28.2)),
    (14.508, 3.5, (1.80052, 49.3)),
    (-71.243, 0.0, None),
    (0.0, 20.56, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.331777, 2.01452e-06, 6.77677e-10, 2.59096e-11, -2.5375e-13, 0.0),
    10: (4.83732, -1.27633e-04, -3.56885e-07, -2.74186e-08, -3.35246e-11, 3.75036e-12),
    11: (-3278.06, -1.04354e-05, -3.24425e-08, -3.55228e-08, 2.46465e-10, 1.36015e-12),
    20: (-689.688, 5.60844e-06, -4.92965e-07, -4.03877e-09, 1.14547e-10, 0.0),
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
