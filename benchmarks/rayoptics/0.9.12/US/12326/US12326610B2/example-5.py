"""US12326610B2/example-5: camera lens, 12 elements, 48.251 mm, f/1.86. RayOptics 0.9.12.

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
EPD = 48.251 / 1.86
HALF_FIELD = 24.1389

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.6669, 5.9145, (1.87383, 28.2)),  # 1
    (89.3248, 0.01, (1.56732, 42.8)),
    (89.3248, 1.2, (1.56476, 44.3)),
    (18.2021, 12.1199, None),
    (-24.3525, 1.2, (1.6355, 33)),  # 5
    (26.7755, 0.01, (1.56732, 42.8)),
    (26.7755, 7.53, (1.61871, 62.6)),
    (-48.9358, 0.738, None),
    (0.0, 2.87, None),  # 9: stop
    (44.1339, 7.8527, (1.59282, 68.6)),  # 10
    (-49.0589, 0.3, None),
    (125.878, 4.6108, (1.5157, 55.8)),
    (-52.7944, 1.8, None),
    (-158.7794, 4.0226, (1.51607, 56.3)),
    (53.8092, 15.2361, None),  # 15
    (-66.8638, 5.0, (1.5157, 55.8)),
    (-32.4883, 3.4679, None),
    (-74.0713, 3.6069, (1.79788, 47)),
    (-38.6479, 6.3104, None),
    (-24.659, 1.2, (1.61615, 34.6)),  # 20
    (-86.8721, 12.9, None),
    (0.0, 2.1, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -6.37727e-06, -1.76312e-09, 3.35755e-11, -5.80543e-14),
    13: (0.0, 1e-05, 3.57664e-09, 0.0, 0.0),
    14: (0.0, 4.63373e-05, -1.36197e-07, 2.81755e-10, -2.83756e-13),
    15: (-1.42129, 5.75463e-05, -1.26605e-07, 2.08207e-10, 0.0),
    16: (0.0, 4.02715e-05, -1.74585e-08, -6.66628e-11, 0.0),
    17: (0.0, 2.94254e-05, -8.09409e-09, -2.80268e-11, -1.55405e-13),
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
