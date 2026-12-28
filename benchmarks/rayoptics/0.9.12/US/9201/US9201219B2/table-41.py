"""US9201219B2/table-41: camera lens, 10 elements, 89.49 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 89.49 / 2.88
HALF_FIELD = 21.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6222.464, 2.5, (1.6968, 55.5)),  # 1
    (51.279, 21.25, None),
    (61.446, 6.79, (1.8042, 46.5)),
    (1046.985, 4.3, None),
    (78.658, 5.79, (1.59282, 68.6)),  # 5
    (-476.802, 13.17, None),
    (-270.658, 2.0, (1.58913, 61.2)),
    (99.474, 5.71, None),
    (0.0, 6.25, None),  # 9: stop
    (-43.405, 1.4, (1.76182, 26.6)),  # 10
    (101.96, 7.14, (1.497, 81.6)),
    (-43.751, 0.25, None),
    (67.056, 5.29, (1.8061, 40.7)),
    (-135.096, 5.68, None),
    (-192.704, 1.5, (1.56732, 42.8)),  # 15
    (63.121, 5.76, None),
    (-310.957, 4.62, (1.8061, 33.3)),
    (-51.98, 4.29, None),
    (-47.283, 1.45, (1.51742, 52.2)),
    (-116.387, 71.591495, None),  # 20
]

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.612e-06),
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
