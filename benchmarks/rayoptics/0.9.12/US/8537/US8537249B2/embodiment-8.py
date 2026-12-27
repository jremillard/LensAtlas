"""US8537249B2/embodiment-8: camera lens, 13 elements, 15.45 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 15.45 / 3.61
HALF_FIELD = 38.1157

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.4275, 1.0, (1.84666, 23.8)),  # 1
    (19.9036, 5.4595, (1.772, 50)),
    (789.187, 1.1121, None),
    (-1212.7336, 0.85, (1.91082, 35.2)),
    (9.995, 3.7197, None),  # 5
    (-24.5849, 1.0, (1.694, 56.3)),
    (36.1331, 0.15, None),
    (21.1377, 1.9397, (1.94595, 18)),
    (155.3315, 14.8073, None),
    (10.007, 2.1554, (1.70154, 41.1)),  # 10
    (17.0094, 0.15, None),
    (9.5917, 0.5, (1.90366, 31.3)),
    (6.2116, 2.5722, (1.512, 52.1)),
    (13.3104, 2.2798, None),
    (0.0, 3.5, None),  # 15: stop
    (16.6001, 3.1714, (1.5425, 62.9)),
    (-10.9398, 0.5, (1.78472, 25.7)),
    (-16.7914, 3.1, None),
    (19.9995, 0.6, (1.8061, 33.3)),
    (11.346, 4.6826, None),  # 20
    (-17.8052, 0.6, (1.8061, 33.3)),
    (-37.2607, 2.3035, None),
    (95.8808, 3.8966, (1.81, 41)),
    (-38.5483, 14.949486, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.69002e-06, 0.0),
    6: (0.0, 1.32707e-05, 1.78869e-07),
    14: (0.0, 1.86448e-04, 1.70072e-06),
    16: (0.0, -8.76199e-05, 3.00389e-07),
    24: (0.0, 2.15266e-06, -1.17156e-08),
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
