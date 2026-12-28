"""US9086560B2/example-3: wide-angle lens, 16 elements, 13 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 13 / 2.7
HALF_FIELD = 45.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (847.458, 3.0, (1.651, 56.2)),  # 1
    (28.102, 13.6, None),
    (63.747, 3.0, (1.7725, 49.6)),
    (36.375, 10.66, None),
    (-86.215, 1.8, (1.59522, 67.7)),  # 5
    (119.429, 9.23, None),
    (-44.775, 2.0, (1.92286, 18.9)),
    (1714.442, 8.42, (1.65412, 39.7)),
    (-33.074, 26.4, None),
    (197.128, 5.33, (1.72825, 28.5)),  # 10
    (-72.257, 33.64, None),
    (29.603, 3.08, (1.80809, 22.8)),
    (185.07, 0.65, None),
    (-407.908, 1.6, (1.7725, 49.6)),
    (31.864, 8.85, None),  # 15
    (-75.223, 3.59, (1.48749, 70.2)),
    (-17.417, 1.6, (1.883, 40.8)),
    (-24.703, 1.3, None),
    (0.0, 5.72, None),  # 19: stop
    (87.982, 1.6, (1.85026, 32.3)),  # 20
    (17.503, 7.94, (1.51633, 64.1)),
    (-17.841, 1.26, None),
    (-16.468, 1.6, (1.85026, 32.3)),
    (49.812, 6.27, (1.51633, 64.1)),
    (-33.178, 4.38, None),  # 25
    (598.893, 9.69, (1.43875, 94.9)),
    (-23.442, 0.5, None),
    (397.652, 3.3, (1.80809, 22.8)),
    (-109.486, 2.75, None),
    (0.0, 37.84, (1.51633, 64.1)),  # 30
    (0.0, 19.5, (1.80518, 25.4)),
    (0.0, 7.115291, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.36304e-05, -1.77502e-08, 2.19429e-11, -1.54325e-14, 5.27346e-18),
    3: (0.0, -1.34503e-05, 8.2944e-09, -8.27574e-13, -2.30687e-14, 2.89696e-17),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
