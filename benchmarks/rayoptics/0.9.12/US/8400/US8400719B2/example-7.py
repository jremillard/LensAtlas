"""US8400719B2/example-7: camera lens, 8 elements, 17.294 mm, f/1.83. RayOptics 0.9.12.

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
EPD = 17.294 / 1.83
HALF_FIELD = 32.5142

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.6645, 3.4119, (1.883, 40.8)),  # 1
    (95.596, 0.2, (1.56732, 42.8)),
    (95.596, 1.0, (1.51226, 57.6)),
    (8.4264, 4.9987, None),
    (0.0, 4.2257, None),  # 5: stop
    (-6.5243, 0.7, (1.84065, 23.9)),
    (-368.5524, 0.01, (1.56732, 42.8)),
    (-368.5524, 2.683, (1.883, 40.8)),
    (-9.8388, 0.2, None),
    (0.0, 0.01, None),  # 10
    (96.0534, 2.546, (1.72916, 54.7)),
    (-20.5608, 1.2863, None),
    (-34.1886, 2.8858, (1.72916, 54.7)),
    (-14.9795, 17.354986, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 6.9852e-05, 1.77801e-07, -5.03014e-10),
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
