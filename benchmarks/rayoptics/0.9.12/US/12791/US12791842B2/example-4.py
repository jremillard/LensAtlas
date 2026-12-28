"""US12791842B2/example-4: camera lens, 9 elements, 28.802 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 28.802 / 2.86
HALF_FIELD = 37.036

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-33.60557, 0.9, (1.5927, 35.27)),  # 1
    (24.37821, 0.3, None),
    (21.3664, 2.4, (1.8485, 43.79)),
    (-64.21743, 0.1, (1.56093, 36.64)),
    (-64.21743, 1.0, None),  # 5
    (0.0, 4.1, None),  # 6: stop
    (48.57194, 2.7, (2.001, 29.12)),
    (-16.54854, 0.7, (1.71736, 29.57)),
    (50.38696, 3.8, None),
    (-11.12244, 1.0, (1.80809, 22.74)),  # 10
    (-43.70934, 0.2, None),
    (-628.97652, 7.0, (1.75501, 51.15)),
    (-16.5602, 4.3, None),
    (326.4043, 3.9, (1.76802, 49.23)),
    (-38.59856, 4.4, None),  # 15
    (-23.79495, 1.0, (1.58144, 40.98)),
    (-129.23419, 9.782, None),
    (0.0, 1.6, (1.5168, 63.88)),
    (0.0, 0.859805, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (4.6512, 1.32957e-05, 3.7189e-08, 0.0, 0.0),
    13: (-0.5677, -1.05001e-05, -8.81582e-08, 4.96402e-10, -7.84585e-13),
    15: (0.0, 1.632e-05, 5.26856e-08, -1.38087e-10, 2.83555e-13),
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
