"""US10281735B2/embodiment-4: camera lens, 11 elements, 85 mm, f/1.24. RayOptics 0.9.12.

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
EPD = 85 / 1.24
HALF_FIELD = 14.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.0, (1.51633, 64.1)),  # 1
    (0.0, 2.0, None),
    (121.371, 3.33, (1.84666, 23.9)),
    (222.042, 0.22, None),
    (69.664, 9.9, (1.497, 81.5)),  # 5
    (-77761.066, 0.15, None),
    (40.105, 12.21, (1.59522, 67.7)),
    (159.244, 2.89, (1.72047, 34.7)),
    (30.35, 6.08, None),
    (67.763, 6.76, (1.7725, 49.6)),  # 10
    (-692.244, 3.65, (1.72047, 34.7)),
    (33.652, 8.02, None),
    (0.0, 7.85, None),  # 13: stop
    (-35.775, 1.95, (1.6727, 32.1)),
    (63.478, 10.17, (1.881, 40.1)),  # 15
    (-50.818, 0.15, None),
    (247.394, 4.15, (1.854, 40.4)),
    (-137.022, 0.8, None),
    (257.38, 2.03, (1.71736, 29.5)),
    (74.361, 3.5, (1.881, 40.1)),  # 20
    (602.285, 39.7, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.646456, -1.63519e-07, -2.76686e-11, -4.93289e-14, 1.00681e-17),
    18: (7.88575, 3.04672e-07, 3.32275e-10, -1.04662e-12, 1.27587e-15),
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
