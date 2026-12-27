"""US12326610B2/example-3: camera lens, 11 elements, 48.253 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 48.253 / 1.86
HALF_FIELD = 24.1429

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.8033, 5.545, (1.85825, 30.8)),  # 1
    (86.3957, 0.3, None),
    (46.9296, 1.2, (1.497, 81.6)),
    (18.1398, 15.5721, None),
    (-25.7805, 1.2, (1.63816, 31.9)),  # 5
    (26.6896, 0.01, (1.56732, 42.8)),
    (26.6896, 7.53, (1.60063, 64.4)),
    (-49.6378, 0.738, None),
    (0.0, 2.87, None),  # 9: stop
    (40.9347, 8.4088, (1.59282, 68.6)),  # 10
    (-49.0861, 0.3, None),
    (77.8087, 4.0556, (1.5157, 55.8)),
    (-148.217, 1.8, None),
    (51.393, 2.0, (1.51607, 56.3)),
    (21.9384, 12.7743, None),  # 15
    (1484.4729, 5.6021, (1.5157, 55.8)),
    (-39.6408, 5.6673, None),
    (237.7448, 2.5823, (1.81281, 42.8)),
    (-511.5569, 5.6446, None),
    (-20.6064, 1.2, (1.53265, 55.5)),  # 20
    (-71.049, 12.9, None),
    (0.0, 2.1, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 8.30117e-06, 3.7533e-08, 6.41432e-11, -2.10862e-13),
    13: (0.0, 2.22564e-05, 5.27589e-08, 0.0, 0.0),
    14: (0.0, 5.65185e-06, -9.83708e-08, 2.08923e-10, 0.0),
    15: (-1.42129, 2.9672e-05, -1.28984e-07, 2.84244e-10, 0.0),
    16: (0.0, 3.66775e-05, -1.59762e-08, -6.65434e-12, 0.0),
    17: (0.0, 1.83234e-05, -1.96132e-08, 4.85705e-11, -1.88164e-13),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
