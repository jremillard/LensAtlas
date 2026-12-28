"""US12386162B2/example-13: camera lens, 13 elements, 36.52 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 36.52 / 1.85
HALF_FIELD = 30.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-344.23276, 3.0, (1.71736, 29.6)),  # 1
    (31.47663, 8.864, None),
    (-5197.945, 3.0, (1.48749, 70.3)),
    (59.50193, 4.0, (1.94595, 18)),
    (141.00357, 0.152, None),  # 5
    (49.20783, 7.5, (1.603, 65.4)),
    (-563.87665, 4.981, None),
    (39.1148, 6.0, (1.7725, 49.6)),
    (-139.68211, 0.427, None),
    (28.58681, 8.0, (1.59319, 67.9)),  # 10
    (-50.0637, 1.5, (1.6727, 32.2)),
    (19.18437, 5.399, None),
    (0.0, 6.346, None),  # 13: stop
    (0.0, 3.0, None),
    (-22.50724, 1.0, (1.6727, 32.2)),  # 15
    (-81.31951, 0.549, None),
    (-74.31824, 3.0, (1.77377, 47.2)),
    (-35.67165, 0.203, None),
    (180.93759, 5.0, (1.59319, 67.9)),
    (-43.85092, 0.5, None),  # 20
    (-132.62507, 6.0, (1.59319, 67.9)),
    (-29.07561, 0.549, None),
    (317.64282, 3.0, (1.94595, 18)),
    (314.90339, 6.932, None),
    (-26.84153, 1.5, (1.64769, 33.7)),  # 25
    (-77.55848, 7.0, None),
    (0.0, 1.6, (1.5168, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.59558e-06, -1.6118e-09, 2.67206e-12, -4.02129e-15),
    17: (0.0, -1.62012e-05, -2.42502e-08, 1.25145e-10, -1.02694e-12),
    25: (0.0, 7.25982e-06, 1.79235e-08, -4.70327e-11, 2.68072e-14),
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
