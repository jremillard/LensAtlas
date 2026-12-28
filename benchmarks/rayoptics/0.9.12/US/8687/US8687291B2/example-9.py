"""US8687291B2/example-9: telephoto lens, 17 elements, 488.99 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 488.99 / 5.7
HALF_FIELD = 2.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1060.812, 7.87, (1.43387, 95.1)),  # 1
    (-174.666, 0.1, None),
    (70.309, 11.38, (1.43387, 95.1)),
    (223.604, 51.18, None),
    (91.679, 3.7, (1.804, 46.6)),  # 5
    (29.991, 6.82, (1.43387, 95.1)),
    (59.574, 2.0, None),
    (36.875, 8.07, (1.43387, 95.1)),
    (-446.247, 2.0, None),
    (-1295.347, 2.5, (1.60311, 60.6)),  # 10
    (54.53, 39.9, None),
    (0.0, 11.0, None),  # 12: stop
    (167.281, 3.33, (1.51742, 52.4)),
    (-64.161, 1.0, None),
    (95.024, 3.3, (1.62588, 35.7)),  # 15
    (-52.904, 2.0, (1.8061, 33.3)),
    (52.977, 4.29, None),
    (102.69, 3.57, (1.80518, 25.4)),
    (-40.53, 1.61, (1.7725, 49.6)),
    (48.97, 2.16, None),  # 20
    (-312.56, 1.5, (1.883, 40.8)),
    (56.932, 3.0, None),
    (53.955, 4.54, (1.6668, 33)),
    (-90.74, 7.61, None),
    (-45.334, 2.0, (1.59282, 68.6)),  # 25
    (23.149, 6.95, (1.6134, 44.3)),
    (-606.529, 6.3, None),
    (75.876, 8.81, (1.65412, 39.7)),
    (-30.138, 1.8, (1.80809, 22.8)),
    (-182.472, 2.5, None),  # 30
    (0.0, 2.2, (1.51633, 64.1)),
    (0.0, 65.090928, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-407.013, -6.54214e-08, -8.69411e-12, 1.87393e-15, -4.20368e-19, 5.23053e-23),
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
