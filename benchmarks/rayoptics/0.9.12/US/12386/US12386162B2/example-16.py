"""US12386162B2/example-16: camera lens, 13 elements, 36.5 mm, f/1.86. RayOptics 0.9.12.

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
EPD = 36.5 / 1.86
HALF_FIELD = 30.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-133.60683, 2.0, (1.71736, 29.6)),  # 1
    (32.5462, 8.076, None),
    (388.71645, 2.5, (1.48749, 70.3)),
    (65.47753, 4.0, (1.94595, 18)),
    (219.57835, 0.1, None),  # 5
    (57.60424, 7.0, (1.603, 65.4)),
    (-387.08519, 6.523, None),
    (44.24367, 6.0, (1.7725, 49.6)),
    (-104.5283, 0.2, None),
    (31.0949, 9.0, (1.59319, 67.9)),  # 10
    (-42.99037, 1.5, (1.6727, 32.2)),
    (20.68411, 5.399, None),
    (0.0, 6.258, None),  # 13: stop
    (0.0, 3.0, None),
    (-23.39527, 1.0, (1.6727, 32.2)),  # 15
    (-374.05277, 0.224, None),
    (89.21164, 4.0, (1.77377, 47.2)),
    (-62.00927, 1.388, None),
    (-586.47623, 4.5, (1.59319, 67.9)),
    (-38.88857, 0.5, None),  # 20
    (-100.0, 5.5, (1.59319, 67.9)),
    (-29.94109, 0.509, None),
    (59.66877, 3.0, (1.94595, 18)),
    (59.44379, 6.722, None),
    (-32.82899, 1.5, (1.64769, 33.7)),  # 25
    (-177.92654, 7.0, None),
    (0.0, 1.6, (1.5168, 63.9)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.04917e-06, -1.42831e-09, 4.66129e-12, -6.33796e-15),
    17: (0.0, 1.6596e-05, 5.96989e-08, -6.57382e-11, 1.19611e-13),
    18: (0.0, 2.95825e-05, 7.91633e-08, 0.0, 0.0),
    25: (0.0, 4.39415e-06, -1.10198e-08, 5.26933e-11, -1.66739e-13),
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
# From surface 26, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
