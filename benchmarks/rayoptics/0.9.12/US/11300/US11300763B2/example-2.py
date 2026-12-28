"""US11300763B2/example-2: telephoto lens, 17 elements, 292.5 mm, f/2.91. RayOptics 0.9.12.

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
EPD = 292.5 / 2.91
HALF_FIELD = 4.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (188.273, 11.23, (1.59349, 67)),  # 1
    (-503.174, 94.27, None),
    (57.957, 11.11, (1.43387, 95.1)),
    (-689.601, 0.2, None),
    (260.836, 1.7, (1.85478, 24.8)),  # 5
    (38.276, 1.73, None),
    (39.048, 8.19, (1.43387, 95.1)),
    (135.287, 7.88, None),
    (46.526, 5.01, (1.89286, 20.4)),
    (135.378, 0.3, None),  # 10
    (72.225, 1.5, (1.8042, 46.5)),
    (30.248, 7.75, (1.43875, 94.7)),
    (188.65, 2.0, None),
    (0.0, 1.94, None),  # 14: stop
    (2244.521, 1.1, (1.63854, 55.4)),  # 15
    (36.994, 11.2, None),
    (115.338, 3.47, (1.43875, 94.7)),
    (-76.882, 1.0, None),
    (834.139, 2.43, (1.92286, 20.9)),
    (-87.993, 1.3, (1.56384, 60.7)),  # 20
    (39.072, 3.03, None),
    (-73.039, 1.2, (1.72916, 54.7)),
    (70.746, 2.7, None),
    (68.806, 3.09, (1.51742, 52.4)),
    (-259.482, 10.02, None),  # 25
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 2.0, None),
    (86.337, 8.7, (1.6134, 44.3)),
    (-41.712, 1.7, (1.43875, 94.7)),
    (47.34, 0.75, None),  # 30
    (51.354, 9.49, (1.66565, 35.6)),
    (-54.505, 1.2, (1.94595, 18)),
    (-624.434, 52.99, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.28832e-08, -1.45196e-12, 2.18686e-17, -7.31885e-21),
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
