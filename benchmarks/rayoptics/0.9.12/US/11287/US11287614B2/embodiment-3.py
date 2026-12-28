"""US11287614B2/embodiment-3: miniature camera lens, 6 elements, 3.585 mm, f/1.87. RayOptics
0.9.12.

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
EPD = 3.585 / 1.87
HALF_FIELD = 41.405

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.059, None),  # 1: stop
    (4.895, 0.272, (1.5463, 55.82)),
    (101.548, 0.06, None),
    (1.973, 0.25, (1.6782, 19.24)),
    (1.869, 0.369, None),  # 5
    (19.019, 0.596, (1.5467, 55.82)),
    (14.005, 0.052, None),
    (5.662, 0.303, (1.6782, 19.24)),
    (4.813, 0.228, None),
    (5.395, 0.502, (1.5467, 55.82)),  # 10
    (-1.563, 0.439, None),
    (4.002, 0.432, (1.5461, 56.03)),
    (1.019, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.896, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (7.0734, 3.1627e-03, -9.27e-03, -1.2503e-01, 3.058e-01, -3.4447e-01, 1.6382e-01, -2.583e-02),
    3: (-689950.0, -1.8421e-01, 4.0195e-01, -5.1346e-01, 3.466e-01, -1.425e-01, 4.0353e-02, -8.375e-03),
    4: (-4.0209, -3.3886e-01, 5.2729e-01, -4.7167e-01, 6.6424e-02, 2.3684e-01, -4.4739e-02, -5.5259e-02),
    5: (-2.917, -2.4812e-01, 3.2215e-01, -6.7413e-01, 1.6325e+00, -2.273e+00, 1.6076e+00, -2.9881e-01),
    6: (368.18, -5.3681e-02, -1.3122e-01, 2.9411e-01, -8.622e-01, 1.5533e+00, -1.4421e+00, 4.5337e-01),
    7: (-6052.1, -3.5551e-01, -1.8405e-01, 1.1782e+00, -2.4615e+00, 2.4639e+00, -1.1711e+00, 1.9823e-01),
    8: (-348.1, -5.2936e-01, 1.7904e-01, 1.0065e-01, 5.7927e-01, -1.9012e+00, 1.8775e+00, -6.0095e-01),
    9: (-40.913, -3.4281e-01, 2.7327e-02, 3.4907e-01, -4.0868e-01, 1.8106e-01, -3.3969e-02, 9.1228e-03),
    10: (14.954, -1.059e-02, -1.5704e-01, -5.985e-02, 3.2894e-01, -3.3143e-01, 1.401e-01, -2.1714e-02),
    11: (-3.6306, 3.6313e-02, -2.3296e-02, -1.031e-01, 1.5e-01, -7.6726e-02, 1.7882e-02, -1.6513e-03),
    12: (-71.45, -3.2196e-01, 1.3054e-01, 2.4672e-03, -1.4631e-02, 4.3098e-03, -4.9067e-04, 1.3157e-05),
    13: (-5.1289, -1.7526e-01, 1.1739e-01, -4.9906e-02, 1.3854e-02, -2.4066e-03, 2.357e-04, -9.8616e-06),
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
