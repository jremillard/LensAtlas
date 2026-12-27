"""US12800889B2/example-2: camera lens, 13 elements, 87.387 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 87.387 / 1.86
HALF_FIELD = 21.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.237, 6.84, (1.84666, 23.8)),  # 1
    (176.058, 0.201, None),
    (47.311, 7.706, (1.59319, 67.9)),
    (-10977.113, 2.0, (1.84666, 23.8)),
    (30.989, 2.743, None),  # 5
    (40.022, 5.341, (1.59319, 67.9)),
    (158.515, 2.6, None),
    (288.236, 3.092, (1.945944, 18)),
    (-101.965, 1.1, (1.85, 27)),
    (58.937, 13.859, None),  # 10
    (0.0, 4.529, None),  # 11: stop
    (-38.826, 1.1, (1.72, 43.6)),
    (1908.0, 0.2, None),
    (63.919, 7.36, (1.6968, 55.5)),
    (-78.285, 6.736, None),  # 15
    (305.745, 7.228, (1.7725, 49.6)),
    (-38.87, 1.1, (1.84666, 23.8)),
    (-58.392, 16.744, None),
    (-329.356, 4.313, (1.84666, 23.8)),
    (-57.876, 1.6, (1.48749, 70.3)),  # 20
    (88.263, 8.353, None),
    (-38.199, 1.6, (1.834, 37.2)),
    (-96.156, 9.104066, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -4.42907e-06, 2.27606e-10, -3.87693e-12, 4.36472e-15),
    21: (0.0, -3.09349e-06, -4.12964e-09, 3.11255e-12, -9.85811e-15),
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
