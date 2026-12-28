"""US8363333B2/table-24: camera lens, 13 elements, 91.86 mm, f/2.9. RayOptics 0.9.12.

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
EPD = 91.86 / 2.9
HALF_FIELD = 20.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.345, 2.8, (1.7859, 43.9)),  # 1
    (32.682, 0.2, (1.52972, 42.7)),
    (31.959, 14.964, None),
    (235.757, 4.74, (1.72916, 54.7)),
    (-172.841, 0.5, None),  # 5
    (64.16, 5.58, (1.60311, 60.7)),
    (721.891, 3.8, None),
    (-8034.427, 1.8, (1.56384, 60.8)),
    (40.294, 10.761, None),
    (-47.886, 2.5, (1.70154, 41.2)),  # 10
    (45.43, 12.442, (1.83481, 42.7)),
    (-48.059, 18.494, None),
    (0.0, 26.927, None),  # 13: stop
    (188.026, 5.213, (1.497, 81.6)),
    (-69.841, 0.1, None),  # 15
    (69.149, 7.326, (1.58913, 61.2)),
    (-57.687, 4.745, (1.84666, 23.8)),
    (-346.12, 2.5, None),
    (564.418, 1.9, (1.60562, 43.7)),
    (42.724, 3.83, None),  # 20
    (2782.398, 1.9, (1.788, 47.5)),
    (68.41, 1.977, None),
    (63.292, 4.649, (1.80518, 25.5)),
    (1242.526, 66.285679, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.084e-08, -2.757e-10, -1.998e-13, -5.903e-16),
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
