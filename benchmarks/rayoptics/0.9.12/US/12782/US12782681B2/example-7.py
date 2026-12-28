"""US12782681B2/example-7: wide-angle lens, 6 elements, 2.963 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.963 / 2.57
HALF_FIELD = 52.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.538, 0.4, (1.5439, 56)),  # 1
    (2.004, 0.75, None),
    (0.0, 0.09, None),  # 3: stop
    (-18.22, 0.85, (1.5439, 56)),
    (-2.042, 0.07, None),  # 5
    (5.785, 1.22, (1.5439, 56)),
    (-2.686, 0.05, None),
    (-7.121, 0.3, (1.6707, 19.3)),
    (8.8, 0.33, None),
    (2.576, 0.55, (1.5439, 56)),  # 10
    (3.399, 0.65, None),
    (2.148, 0.6, (1.6391, 23.5)),
    (1.542, 0.58, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-6.28931, 4.16536e-02, -1.27342e-02, 2.04754e-03, -1.38619e-04, 0.0),
    2: (-7.13889, 1.9969e-01, -1.08505e-02, -2.1495e-04, 2.358e-02, 0.0),
    4: (0.0, -6.01295e-02, -5.30816e-02, 4.26704e-02, -7.62943e-02, 0.0),
    5: (0.0, -5.08759e-02, -2.02665e-02, 6.23772e-03, -1.1512e-02, 0.0),
    6: (0.0, -6.4375e-03, -4.76298e-03, 2.66962e-04, 0.0, 0.0),
    7: (0.0, -6.02636e-02, 2.87875e-02, -6.34031e-03, 0.0, 0.0),
    8: (0.0, -5.17712e-02, 3.57924e-02, -7.0199e-03, 0.0, 0.0),
    9: (0.0, -9.45214e-03, 1.96647e-02, -3.46866e-03, 0.0, 0.0),
    10: (0.0, -2.47074e-02, -2.47926e-03, 2.66088e-04, -3.24499e-05, 0.0),
    11: (0.0, 2.58321e-03, -7.89756e-03, 1.20035e-03, -9.34877e-05, 0.0),
    12: (-0.36337, -1.02392e-01, 1.79814e-02, -2.19312e-03, 4.626e-05, -2.34196e-07),
    13: (-3.17912, -5.13866e-02, 1.16378e-02, -1.61568e-03, 1.09141e-04, -2.91799e-06),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
