"""US7755854B2/example-12: miniature camera lens, 4 elements, 4 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 4 / 2.88
HALF_FIELD = 29.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (1.871, 0.8, (1.5318, 56)),
    (-2.598, 0.05, None),
    (1439.436, 0.4, (1.583, 30)),
    (1.565, 0.5, None),  # 5
    (-9.869, 0.8, (1.5318, 56)),
    (-1.685, 0.37, None),
    (-57.384, 0.77, (1.5318, 56)),
    (1.775, 0.4, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.216222, -1.76276e-02, -1.13146e-02, -2.78349e-02, 0.0, 0.0),
    3: (4.4271, 1.20064e-01, -9.62069e-02, 3.44467e-02, 0.0, 0.0),
    4: (-30.0, -1.39393e-02, 2.06359e-02, -1.20054e-02, 0.0, 0.0),
    5: (-3.86511, 4.10207e-03, 1.01326e-01, -4.00175e-02, 3.38549e-03, 0.0),
    6: (11.42, -4.01998e-03, -3.94345e-02, 9.48913e-02, -3.52751e-02, 0.0),
    7: (-2.53652, -8.44568e-02, 4.89645e-02, -1.66288e-02, 3.04939e-02, -1.02838e-02),
    8: (30.0, -2.70325e-01, 1.36067e-01, -1.60495e-02, -1.0076e-02, 2.93549e-03),
    9: (-9.13345, -1.16656e-01, 4.27449e-02, -1.18055e-02, 1.69996e-03, -1.13271e-04),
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
