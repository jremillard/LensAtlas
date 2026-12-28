"""US7777974B2/example-3: camera lens, 11 elements, 62.2 mm, f/2.94. RayOptics 0.9.12.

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
EPD = 62.2 / 2.94
HALF_FIELD = 19.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.155, 1.2, (1.81554, 44.35)),  # 1
    (21.627, 3.13, None),
    (26.048, 4.97, (1.8044, 39.57)),
    (-92.734, 1.95, None),
    (24.946, 2.82, (1.603, 65.47)),  # 5
    (76.3, 1.29, None),
    (-105.025, 1.2, (1.64769, 33.79)),
    (21.392, 2.96, None),
    (0.0, 2.38, None),  # 9: stop
    (-28.665, 1.2, (1.72825, 28.46)),  # 10
    (67.54, 4.74, (1.6779, 50.7)),
    (-26.943, 0.2, None),
    (644.209, 2.6, (1.7859, 44.18)),
    (-40.34, 1.1, None),
    (-136.79, 2.62, (1.7552, 27.51)),  # 15
    (-36.281, 1.2, (1.651, 56.17)),
    (29.881, 11.92, None),
    (49.534, 8.38, (1.63854, 55.48)),
    (-40.027, 1.2, (1.75692, 31.59)),
    (-133.204, 38.487937, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0423, -2.0662e-06, -1.8298e-08, 1.1e-10, -2.6219e-13),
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
