"""US12687709B2/example-2: camera lens, 16 elements, 102.9 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 102.9 / 2.91
HALF_FIELD = 12.025

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-970.6344, 3.13, (1.83481, 42.73)),  # 1
    (-155.1786, 0.2, None),
    (81.0511, 1.2, (1.85451, 25.15)),
    (39.5973, 6.92, (1.59319, 67.9)),
    (1859.7639, 0.2, None),  # 5
    (47.279, 4.1, (1.59319, 67.9)),
    (216.5762, 4.6, None),
    (-224.7372, 1.1, (1.5186, 69.89)),
    (47.2726, 1.597, None),
    (121.819, 1.1, (1.72047, 34.71)),  # 10
    (29.0024, 2.61, (1.94595, 17.98)),
    (45.9042, 25.347, None),
    (0.0, 25.096, None),  # 13: stop
    (78.57, 2.4, (1.83481, 42.73)),
    (-637.4162, 0.2, None),  # 15
    (79.2597, 1.1, (1.85451, 25.15)),
    (32.0633, 5.3, (1.59319, 67.9)),
    (-121.6144, 2.2, None),
    (152.5421, 1.1, (1.95375, 32.33)),
    (46.0324, 2.0, None),  # 20
    (95.1769, 1.1, (1.5186, 69.89)),
    (24.2848, 3.2, (1.94595, 17.98)),
    (29.7026, 3.0, None),
    (36.4143, 1.1, (2.00069, 25.46)),
    (22.729, 8.21, (1.8044, 39.61)),  # 25
    (309.1328, 22.99, None),
    (-23.6207, 1.5, (1.5168, 64.14)),
    (-38.5736, 16.836067, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    27: (0.0, 1.19399e-05, 2.04728e-08, -7.55581e-11, 2.43965e-13, -1.8636e-16),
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
