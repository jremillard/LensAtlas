"""US12386161B2/example-5: camera lens, 15 elements, 84 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 84 / 1.44
HALF_FIELD = 14.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (90.525, 4.22, (1.76385, 48.5)),  # 1
    (209.644, 0.2, None),
    (61.314, 6.71, (1.59522, 67.7)),
    (204.455, 0.2, None),
    (50.907, 12.2, (1.497, 81.5)),  # 5
    (-130.72, 1.6, (1.8061, 33.3)),
    (72.226, 3.99, None),
    (155.728, 3.81, (1.94594, 18)),
    (-273.024, 0.2, None),
    (493.162, 1.4, (1.673, 38.3)),  # 10
    (34.6, 13.37, None),
    (0.0, 1.57, None),  # 12: stop
    (323.382, 1.4, (1.73465, 28.3)),
    (24.447, 6.95, (1.8707, 40.7)),
    (86.688, 6.2, None),  # 15
    (37.184, 4.58, (1.90043, 37.4)),
    (282.676, 1.4, (1.68167, 31.4)),
    (38.658, 3.09, None),
    (86.149, 6.0, (1.85135, 40.1)),
    (-89.241, 1.0, None),  # 20
    (355.236, 5.36, (2.00069, 25.5)),
    (-41.762, 1.2, (1.77047, 29.7)),
    (32.53, 9.05, None),
    (-28.121, 1.2, (1.85478, 24.8)),
    (-48.897, 0.15, None),  # 25
    (207.303, 4.46, (2.001, 29.1)),
    (-93.322, 13.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -1.35818e-05, -1.76204e-08, -5.55965e-11),
    20: (0.0, -9.59369e-06, -1.3257e-08, -3.11565e-11),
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
