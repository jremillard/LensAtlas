"""US12386161B2/example-2: camera lens, 14 elements, 83 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 83 / 1.25
HALF_FIELD = 14.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (75.91, 7.6, (1.76385, 48.5)),  # 1
    (278.185, 0.2, None),
    (81.251, 4.11, (1.59282, 68.6)),
    (137.891, 0.83, None),
    (75.102, 13.89, (1.497, 81.5)),  # 5
    (-89.633, 1.86, (1.8919, 37.1)),
    (128.606, 6.52, None),
    (-1506.651, 4.06, (1.94594, 18)),
    (-117.758, 0.2, None),
    (-19994.632, 1.4, (1.8061, 33.3)),  # 10
    (52.584, 17.27, None),
    (0.0, 4.81, None),  # 12: stop
    (-83.985, 1.4, (1.69895, 30.1)),
    (47.79, 10.25, (1.8707, 40.7)),
    (-110.778, 5.29, None),  # 15
    (41.915, 8.74, (1.6968, 55.5)),
    (-173.265, 1.4, (1.69895, 30.1)),
    (89.247, 1.05, None),
    (88.271, 8.63, (1.85135, 40.1)),
    (-134.588, 1.0, None),  # 20
    (71.964, 4.69, (1.92286, 20.9)),
    (-316.497, 1.2, (1.77047, 29.7)),
    (27.7, 8.93, None),
    (-37.015, 2.0, (1.88202, 37.2)),
    (-58.504, 15.69, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -4.61083e-06, -2.59781e-09, -1.59591e-12),
    20: (0.0, -1.47775e-06, -2.06115e-09, -1.05938e-12),
    24: (0.0, 1.57806e-05, -2.19149e-08, 4.05207e-11),
    25: (0.0, 1.37873e-05, -1.94341e-08, 4.25441e-11),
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
