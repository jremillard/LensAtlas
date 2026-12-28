"""US12566315B2/embodiment-3: telephoto lens, 4 elements, 11.795 mm, f/3.47. RayOptics 0.9.12.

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
EPD = 11.795 / 3.47
HALF_FIELD = 9.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.352, None),  # 1: stop
    (3.492, 1.427, (1.5444, 55.82)),
    (-4.212, 0.08, None),
    (-2.793, 0.954, (1.6153, 25.94)),
    (-5.623, 1.033, None),  # 5
    (-4.657, 1.024, (1.5444, 55.82)),
    (11.663, 0.428, None),
    (4.07, 0.666, (1.661, 20.53)),
    (4.243, 4.072, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 1.146, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.75917, -7.5753e-03, -6.0945e-05, -1.0969e-03, 1.1103e-03, -8.4549e-04, 3.9339e-04, -1.1216e-04, 1.7197e-05, -1.0737e-06),
    3: (-7.2548, 1.0541e-02, -1.8698e-02, 1.4074e-02, 3.2794e-04, -1.0386e-02, 8.4848e-03, -3.2511e-03, 6.3424e-04, -5.0783e-05),
    4: (-13.916, -1.0845e-02, 1.4942e-02, -1.7887e-02, 2.3406e-02, -2.3425e-02, 1.4152e-02, -4.9853e-03, 9.5601e-04, -7.7318e-05),
    5: (-37.923, 2.9091e-02, -1.7466e-02, 1.3769e-02, -1.4575e-02, 1.0564e-02, -4.7612e-03, 1.2302e-03, -1.4991e-04, 4.4311e-06),
    6: (-40.747, 6.6033e-02, -5.5586e-02, 2.6761e-02, 4.1966e-02, -1.3177e-01, 1.7239e-01, -1.2918e-01, 5.2895e-02, -9.0858e-03),
    7: (76.585, 1.1906e-01, -2.3661e-01, 5.3021e-01, -8.7497e-01, 1.006e+00, -7.961e-01, 4.0685e-01, -1.1693e-01, 1.3595e-02),
    8: (-1.0609, -7.2067e-03, -1.7175e-01, 4.4007e-01, -7.6723e-01, 9.3194e-01, -7.7061e-01, 4.0578e-01, -1.2022e-01, 1.4945e-02),
    9: (-63.681, 5.5075e-02, -2.0269e-01, 3.7535e-01, -5.3061e-01, 5.4285e-01, -3.8355e-01, 1.7535e-01, -4.6181e-02, 5.2714e-03),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
