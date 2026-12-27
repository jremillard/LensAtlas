"""US8654242B2/example-17: miniature camera lens, 4 elements, 4.041 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.041 / 2.88
HALF_FIELD = 36.124

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.004, None),  # 1: stop
    (2.166, 0.667, (1.5447, 56.15)),
    (-9.662, 0.05, None),
    (3.369, 0.3, (1.632, 23.41)),
    (1.504, 0.813, None),  # 5
    (88.347, 0.956, (1.5447, 56.15)),
    (-2.435, 0.559, None),
    (1.709, 0.528, (1.5447, 56.15)),
    (0.997, 0.7, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.30304, 1.0051e-03, -8.8779e-04, -2.367e-03, 5.6888e-03, 0.0, 0.0, 0.0),
    3: (28.128, 3.9928e-02, -4.0265e-02, 1.0559e-01, -5.8458e-02, 0.0, 0.0, 0.0),
    4: (-19.261, -3.3015e-02, -2.368e-02, 8.6145e-02, -4.1031e-03, -3.3236e-02, 0.0, 0.0),
    5: (-3.6779, -1.3736e-02, 2.6633e-02, -2.5386e-02, 5.1478e-02, -2.7594e-02, 0.0, 0.0),
    6: (23.252, 2.8991e-02, -1.634e-02, 1.2472e-02, -4.3172e-03, 5.919e-04, 0.0, 0.0),
    7: (-8.2051, -8.0791e-02, 6.4742e-02, -3.6155e-02, 1.5863e-02, -3.2747e-03, 7.7253e-05, 4.469e-05),
    8: (-7.3049, -1.3561e-01, 2.9873e-02, -2.5393e-03, 5.2932e-04, -1.921e-04, 2.0635e-05, 0.0),
    9: (-3.4495, -8.815e-02, 2.9371e-02, -7.4753e-03, 1.2352e-03, -1.141e-04, 4.3445e-06, 0.0),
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
