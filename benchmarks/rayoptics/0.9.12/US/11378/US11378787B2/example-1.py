"""US11378787B2/example-1: camera lens, 11 elements, 36 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 36 / 1.85
HALF_FIELD = 31.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-101.398, 1.2, (1.8081, 22.8)),  # 1
    (27.457, 1.96, None),
    (43.072, 4.35, (2.001, 29.1)),
    (-76.107, 4.94, None),
    (-43.452, 1.34, (1.51742, 52.4)),  # 5
    (20.892, 6.97, (1.834, 37.2)),
    (-57.86, 2.0, None),
    (0.0, 9.0, None),  # 8: stop
    (-46.158, 2.0, (1.58313, 59.4)),
    (-22.244, 0.49, None),  # 10
    (-25.258, 4.23, (1.834, 37.2)),
    (-10.915, 1.0, (1.80518, 25.4)),
    (219.604, 5.99, None),
    (394.851, 3.23, (1.58913, 61.1)),
    (-59.412, 0.5, None),  # 15
    (-138.542, 5.23, (1.801, 35)),
    (-32.649, 0.5, None),
    (191.652, 3.64, (1.6968, 55.5)),
    (-77.278, 8.75, None),
    (-34.676, 1.0, (1.58144, 40.8)),  # 20
    (99.122, 11.65, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.86457e-05, -8.07285e-08, -1.41532e-10, -1.98576e-12),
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
