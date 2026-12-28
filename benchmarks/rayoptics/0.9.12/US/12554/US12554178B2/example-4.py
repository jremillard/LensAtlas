"""US12554178B2/example-4: camera lens, 20 elements, 97.23 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 97.23 / 2.88
HALF_FIELD = 12.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-87.304, 1.89, (1.90018, 37.5)),  # 1
    (31.676, 14.23, (1.65589, 33.4)),
    (-88.869, 0.1, None),
    (200.218, 4.12, (1.84891, 24)),
    (-176.528, 6.83, None),  # 5
    (60.718, 9.67, (1.49674, 81.7)),
    (-52.644, -0.03, None),
    (-119.201, 1.81, (1.65882, 33.2)),
    (37.467, 3.04, None),
    (102.722, 1.78, (1.84676, 23.8)),  # 10
    (49.442, 5.65, (1.62499, 64.4)),
    (-314.146, 0.2, None),
    (40.889, 6.4, (1.73134, 54.5)),
    (-247.204, 2.82, None),
    (0.0, 3.63, None),  # 15: stop
    (-108.719, 0.79, (1.9006, 37.4)),
    (39.919, 3.05, None),
    (-533.007, 1.22, (1.91521, 32.1)),
    (36.279, 5.43, (1.92286, 18.9)),
    (-171.574, 18.25, None),  # 20
    (89.651, 1.69, (1.92292, 19.3)),
    (44.378, 2.87, None),
    (103.849, 4.96, (1.58313, 59.4)),
    (-65.886, 1.49, None),
    (124.749, 5.76, (1.73746, 53.9)),  # 25
    (-51.253, 9.98, None),
    (-377.683, 4.47, (1.90053, 37.4)),
    (51.355, 7.26, (1.60145, 39)),
    (-33.786, 1.61, None),
    (-40.284, 1.19, (1.58313, 59.4)),  # 30
    (33.956, 7.79, None),
    (-26.018, 7.46, (1.81625, 46.6)),
    (-53.874, -0.06, None),
    (62.385, 5.92, (1.4967, 81.9)),
    (-118.74, 6.71, None),  # 35
    (735.319, 1.83, (1.70004, 30.1)),
    (112.303, 14.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, 1.42671e-06, 4.18018e-09, 1.15895e-12, 5.19331e-15),
    24: (0.0, 1.75596e-06, 4.29665e-09, -3.88295e-12, 1.80763e-14),
    30: (0.0, -8.56454e-06, 7.60633e-08, -3.68738e-10, 5.42586e-13),
    31: (0.0, -6.48869e-06, 7.22512e-08, -3.07607e-10, 4.08475e-13),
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
