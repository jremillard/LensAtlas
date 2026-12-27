"""US9625689B2/example-6: camera lens, 16 elements, 29 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 29 / 1.45
HALF_FIELD = 37.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58.989, 2.4, (1.741, 52.67)),  # 1
    (29.526, 6.92, None),
    (72.211, 2.1, (1.7725, 49.6)),
    (38.041, 0.2, (1.55389, 38.09)),
    (35.056, 12.5, None),  # 5
    (-43.678, 3.98, (1.744, 44.78)),
    (-43.282, 0.2, None),
    (91.966, 5.5, (1.74806, 50)),
    (-104.422, 3.59, None),
    (-55.0, 2.51, (1.48749, 70.4)),  # 10
    (-41.353, 1.5, (1.51742, 52.31)),
    (-63.431, 0.2, None),
    (-125.764, 1.3, (1.48749, 70.4)),
    (41.948, 0.33, None),
    (43.787, 3.35, (1.834, 37.16)),  # 15
    (93.37, 9.74, None),
    (40.425, 4.23, (1.6968, 55.52)),
    (145.955, 0.2, None),
    (38.368, 6.26, (1.6968, 55.52)),
    (-160.073, 0.2, None),  # 20
    (263.236, 1.3, (1.61266, 44.46)),
    (26.332, 5.0, None),
    (0.0, 5.0, None),  # 23: stop
    (-25.587, 1.3, (1.78472, 25.68)),
    (43.936, 5.35, (1.7725, 49.6)),  # 25
    (-83.081, 2.23, None),
    (344.521, 4.42, (1.755, 52.31)),
    (-50.243, 0.2, None),
    (-102.612, 4.73, (1.7725, 49.61)),
    (-33.734, 37.31994, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.8446, 2.0939e-07, -8.0112e-10, -1.9789e-12),
    26: (-40.1094, 5.0595e-06, 2.8635e-08, -4.4389e-11),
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
