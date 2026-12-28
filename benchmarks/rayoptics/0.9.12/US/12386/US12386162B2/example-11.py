"""US12386162B2/example-11: camera lens, 12 elements, 37.63 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 37.63 / 1.85
HALF_FIELD = 30.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-662.8316, 3.0, (1.8092, 33.6)),  # 1
    (33.87219, 9.404, None),
    (-109.33916, 3.0, (1.48749, 70.4)),
    (89.77072, 4.0, (1.94595, 18)),
    (317.57072, 1.945, None),  # 5
    (44.26915, 8.5, (1.48749, 70.4)),
    (-112.47821, 3.972, None),
    (41.20576, 6.5, (1.804, 46.6)),
    (-255.27183, 0.2, None),
    (26.75656, 9.0, (1.59319, 67.9)),  # 10
    (-57.15784, 1.5, (1.6727, 32.2)),
    (17.14008, 5.399, None),
    (0.0, 11.387, None),  # 13: stop
    (0.0, 3.0, None),
    (-21.57444, 1.0, (1.6727, 32.2)),  # 15
    (-1291.1457, 0.2, None),
    (157.44017, 4.5, (1.77377, 47.2)),
    (-44.84339, 0.2, None),
    (155.77289, 9.0, (1.59319, 67.9)),
    (-25.32306, 3.456, None),  # 20
    (71.98835, 3.0, (1.94595, 18)),
    (81.46254, 6.736, None),
    (-41.56282, 1.5, (1.64769, 33.7)),
    (-168.89768, 7.0, None),
    (0.0, 1.6, (1.5168, 64.1)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.90145e-06, -9.52591e-10, -1.08708e-12, -6.77034e-16),
    17: (0.0, 6.23513e-06, -1.23942e-08, 3.34827e-11, -3.01713e-13),
    18: (0.0, 1.88293e-05, 1.24857e-08, 2.84962e-11, -3.23051e-13),
    23: (0.0, 5.43854e-06, -1.52554e-08, 0.0, 0.0),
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
# From surface 24, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
