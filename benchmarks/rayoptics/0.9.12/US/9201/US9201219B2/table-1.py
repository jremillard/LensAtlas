"""US9201219B2/table-1: camera lens, 11 elements, 90.84 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 90.84 / 2.85
HALF_FIELD = 20.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (257.359, 2.0, (1.72916, 54.7)),  # 1
    (39.866, 15.59, None),
    (59.386, 6.62, (1.834, 37.3)),
    (469.064, 4.67, None),
    (73.257, 11.52, (1.48749, 70.4)),  # 5
    (-101.758, 6.38, None),
    (-386.499, 1.45, (1.6727, 32.2)),
    (34.721, 4.58, (1.84666, 23.8)),
    (74.798, 6.13, None),
    (0.0, 6.23, None),  # 10: stop
    (-45.091, 2.0, (1.75211, 25)),
    (53.483, 9.2, (1.497, 81.6)),
    (-43.476, 2.9, None),
    (53.289, 6.2, (1.8045, 39.6)),
    (-139.359, 5.68, None),  # 15
    (917.77, 1.5, (1.6398, 34.6)),
    (42.729, 5.22, None),
    (120.465, 5.6, (1.80518, 25.5)),
    (-70.785, 4.17, None),
    (-78.286, 1.45, (1.72342, 38)),  # 20
    (144.24, 66.647369, None),
]

ASPHERES = {  # surface: K, A4
    15: (0.0, 1.69e-06),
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
