"""US8917457B2/example-8: miniature camera lens, 5 elements, 4.088 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3  # not given in the patent
EPD = 4.088 / 2.4
HALF_FIELD = 35.803

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.78, 0.496, (1.5447, 56.15)),  # 1
    (41.952, 0.025, None),
    (0.0, 0.075, None),  # 3: stop
    (2.634, 0.239, (1.632, 23.41)),
    (1.407, 0.681, None),  # 5
    (2.215, 0.255, (1.5447, 56.15)),
    (2.413, 0.519, None),
    (-5.003, 0.603, (1.5447, 56.15)),
    (-1.736, 0.25, None),
    (1.435, 0.474, (1.53048, 55.72)),  # 10
    (0.859, 0.888, None),
    (0.0, 0.145, (1.51633, 64.14)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.70481, -1.3313e-02, -8.4362e-03, 1.7965e-03, -1.4921e-03, 0.0, 0.0, 0.0),
    2: (-50.0, -4.4141e-02, 1.7111e-01, -2.1221e-01, 1.0379e-01, 0.0, 0.0, 0.0),
    4: (-24.613, -3.786e-02, 1.7738e-01, -2.1447e-01, 9.2606e-02, 2.1759e-03, 0.0, 0.0),
    5: (-6.1916, 7.0933e-02, 4.9933e-02, -3.2122e-02, -4.2435e-02, 4.862e-02, 0.0, 0.0),
    6: (-8.6217, -4.4078e-03, -1.2443e-02, 1.3738e-02, -4.9632e-03, 3.7169e-04, 0.0, 0.0),
    7: (-9.2416, -4.8397e-03, -1.524e-02, 9.0521e-03, -1.5714e-03, -1.0856e-04, 0.0, 0.0),
    8: (-200.0, -4.4631e-02, 2.7562e-02, -1.1795e-02, 2.4813e-03, -8.0763e-05, 0.0, 0.0),
    9: (-3.6661, -6.8754e-02, 4.3819e-02, -1.874e-02, 1.0075e-02, -2.5813e-03, 2.9099e-05, 5.313e-05),
    10: (-11.587, -1.717e-01, 6.9062e-02, -1.1737e-02, 3.5704e-04, 1.2705e-04, -1.0704e-05, 0.0),
    11: (-4.585, -9.9485e-02, 3.6976e-02, -1.0091e-02, 1.8092e-03, -1.953e-04, 9.3741e-06, 0.0),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
