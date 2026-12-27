"""US8400719B2/example-5: camera lens, 9 elements, 16.707 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 16.707 / 1.76
HALF_FIELD = 33.5429

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.6444, 2.7704, (1.72916, 54.7)),  # 1
    (40.8874, 0.2, None),
    (19.5488, 1.0, (1.48749, 70.4)),
    (7.9918, 5.4548, None),
    (0.0, 3.5359, None),  # 5: stop
    (-7.703, 0.7, (1.61841, 35.6)),
    (16.9698, 0.01, (1.56732, 42.8)),
    (16.9698, 3.7583, (1.883, 40.8)),
    (-14.8997, 0.2, None),
    (41.5813, 3.4616, (1.883, 40.8)),  # 10
    (-14.0175, 0.01, (1.56732, 42.8)),
    (-14.0175, 0.7, (1.78186, 25.7)),
    (37.4426, 0.2, None),
    (41.6986, 2.5, (1.79656, 46.9)),
    (-26.1476, 16.496013, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 9.48672e-06, -1.25461e-07, 5.5488e-10),
    14: (0.0, 5.69581e-05, 4.22989e-07, 1.28103e-08),
    15: (-1.64452, 1.26186e-04, 4.12313e-07, 2.08508e-08),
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
