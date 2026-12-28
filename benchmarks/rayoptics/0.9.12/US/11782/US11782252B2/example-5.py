"""US11782252B2/example-5: wide-angle lens, 13 elements, 21.36 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 21.36 / 1.85
HALF_FIELD = 45.365

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (60.455, 3.12, (2.00069, 25.5)),  # 1
    (83.364, 0.2, None),
    (52.627, 2.3, (1.883, 40.8)),
    (18.52, 9.82, None),
    (380.179, 2.0, (1.58313, 59.4)),  # 5
    (19.986, 4.17, None),
    (31.813, 5.06, (2.00069, 25.5)),
    (352.505, 7.81, None),
    (-26.377, 1.15, (1.5927, 35.3)),
    (114.847, 1.8, None),  # 10
    (52.014, 4.14, (1.95375, 32.3)),
    (-54.889, 5.59, None),
    (0.0, 1.0, None),  # 13: stop
    (40.351, 6.53, (1.497, 81.5)),
    (-20.264, 1.2, (2.00272, 19.3)),  # 15
    (-293.49, 6.78, None),
    (26.201, 5.79, (1.55032, 75.5)),
    (-68.817, 2.81, None),
    (33.568, 3.23, (1.98612, 16.5)),
    (97.502, 2.9, None),  # 20
    (-1614.174, 1.3, (1.64769, 33.8)),
    (38.517, 4.86, None),
    (-92.931, 1.7, (1.88202, 37.2)),
    (124.28, 0.15, None),
    (33.861, 5.36, (1.497, 81.5)),  # 25
    (178.767, 13.02, None),
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.97503e-06, -8.53634e-09, 2.86069e-11, -4.04056e-14),
    6: (0.0, -2.33351e-05, -6.00018e-08, 7.47792e-11, -3.86825e-13),
    23: (0.0, -8.94876e-05, 3.16064e-07, -1.13913e-09, 0.0),
    24: (0.0, -3.4819e-05, 4.0897e-07, -8.9866e-10, 0.0),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
