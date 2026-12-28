"""US12687709B2/example-5: camera lens, 17 elements, 102.9 mm, f/2.85. RayOptics 0.9.12.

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
EPD = 102.9 / 2.85
HALF_FIELD = 12.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (281.4565, 4.042, (1.8485, 43.79)),  # 1
    (-254.6508, 2.526, None),
    (114.524, 1.2, (1.85451, 25.15)),
    (40.7834, 7.528, (1.59319, 67.9)),
    (-338.1593, 0.2, None),  # 5
    (42.8169, 3.939, (1.59319, 67.9)),
    (155.8083, 3.0, None),
    (-223.9031, 1.223, (1.5186, 69.89)),
    (42.816, 2.098, None),
    (151.8246, 1.2, (1.7495, 35.25)),  # 10
    (30.8506, 3.79, (1.94594, 17.98)),
    (53.8828, 23.577, None),
    (0.0, 21.246, None),  # 13: stop
    (108.3408, 3.055, (1.8485, 43.79)),
    (-203.442, 0.2, None),  # 15
    (67.4695, 1.2, (1.85451, 25.15)),
    (31.8859, 6.5, (1.59319, 67.9)),
    (-140.2381, 2.0, None),
    (216.9695, 1.2, (1.8919, 37.13)),
    (33.9171, 3.218, None),  # 20
    (126.0145, 1.2, (1.59349, 67)),
    (27.2774, 3.571, (1.94594, 17.98)),
    (40.9231, 2.0, None),
    (35.5779, 5.995, (1.83481, 42.73)),
    (166.9394, 1.0, None),  # 25
    (117.0398, 2.0, (1.902, 25.26)),
    (22.65, 10.0, (1.762, 40.11)),
    (-2467.5977, 14.472, None),
    (-19.9041, 1.2, (1.5168, 64.13)),
    (-33.779, 16.993141, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    29: (0.0, 1.9594e-05, -1.65107e-08, 2.48794e-10, -8.47293e-13, 1.5741e-15),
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
