"""US12455430B2/example-22: camera lens, 10 elements, 51.5 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 51.5 / 1.85
HALF_FIELD = 22.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-47.35217, 2.5, (1.6727, 32.2)),  # 1
    (94.4797, 3.5, (1.94595, 18)),
    (340.13397, 3.236, None),
    (-287.21979, 5.0, (1.72916, 54.6)),
    (-56.3493, 0.1, None),  # 5
    (35.86692, 6.0, (1.804, 46.6)),
    (-2318.4351, 0.2, None),
    (45.6733, 7.0, (1.59319, 67.9)),
    (-80.81919, 1.5, (1.64769, 33.7)),
    (23.62983, 4.933, None),  # 10
    (0.0, 12.719, None),  # 11: stop
    (0.0, 3.0, None),
    (-19.53832, 1.1, (1.7552, 27.6)),
    (-43.1821, 1.5, None),
    (190.26772, 7.0, (1.75501, 51.2)),  # 15
    (-24.77289, 2.111, None),
    (-104.87147, 2.5, (1.94595, 18)),
    (-78.84438, 14.09, None),
    (-38.56539, 1.9, (1.64769, 33.7)),
    (-200.67448, 7.0, None),  # 20
    (0.0, 1.6, (1.5168, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.58615e-06, -8.54477e-10, -4.09102e-13, 5.85218e-16),
    15: (0.0, 4.66858e-07, -2.10629e-08, 1.67228e-10, -2.90665e-13),
    16: (0.0, 8.47233e-06, 2.18602e-10, 2.67616e-11, 1.23427e-13),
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
# From surface 20, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[19:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
