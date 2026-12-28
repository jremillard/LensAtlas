"""US10585264B2/embodiment-2: miniature camera lens, 6 elements, 3.735 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.735 / 1.8
HALF_FIELD = 43.235

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.061, None),  # 1: stop
    (3.274, 0.621, (1.9809, 40)),
    (7.159, 0.073, None),
    (5.509, 0.602, (1.5085, 48.6)),
    (-10.989, 0.068, None),  # 5
    (-4.816, 0.253, (1.6107, 25.3)),
    (-2.349, 0.078, None),
    (-1.588, 0.225, (1.615, 25.3)),
    (-7.501, 0.102, None),
    (4.959, 0.987, (1.544, 56.2)),  # 10
    (-1.962, 0.771, None),
    (-2.557, 0.53, (2.0552, 42.03)),
    (4.764913, 0.264, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.131, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.1345, -4.1058043e-02, -5.524594e-03, -5.44446e-04, -2.1787246e-02, 2.8019981e-02, -1.7818745e-02, 2.388546e-03),
    3: (29.621, -1.8072823e-01, 6.4342608e-02, -3.1418256e-02, 8.568291e-03, -2.814392e-03, -2.253499e-03, 6.49502e-04),
    4: (17.186, -1.9695018e-01, 4.9433501e-02, 2.279364e-02, -1.9467865e-02, 1.1065387e-02, -1.1049152e-02, 1.037305e-03),
    5: (-167.46, -1.0193339e-01, -1.6975251e-01, 1.6985703e-01, -5.0468424e-02, 3.125915e-03, -1.287977e-03, 8.85e-05),
    6: (9.3401, -6.7458677e-02, -1.7474738e-01, 1.3587681e-01, 3.45611e-03, -9.492077e-03, -3.249709e-03, 1.043515e-03),
    7: (-1.5331, -3.0137019e-02, -8.399449e-02, 8.5327535e-02, -1.7826828e-02, 2.423433e-03, -2.256524e-03, 2.85832e-04),
    8: (-0.16178, -1.6318377e-02, 5.6384275e-02, 2.6822757e-02, -1.3960236e-02, -5.43181e-03, 2.39095e-03, 2.15e-05),
    9: (-100.48, -7.1810639e-02, 8.3701635e-02, -1.574063e-02, -3.84542e-04, 1.000907e-03, -1.88271e-04, -9.63e-06),
    10: (9.284, -5.60967e-02, 2.2213862e-02, -2.2312498e-02, 5.806983e-03, -1.299752e-03, -1.2e-05, 1.42311e-04),
    11: (-0.053009, 1.0100155e-01, -3.0870657e-02, 2.014973e-03, -3.66119e-04, -3.12524e-04, 1.10711e-04, 3.82e-05),
    12: (-0.097186, 3.0105912e-02, -5.4351595e-02, 2.4520795e-02, -7.243453e-03, 9.3605e-04, 1.53552e-04, -3.68e-05),
    13: (-0.88272, -4.8415091e-02, 6.558382e-03, -4.25544e-04, -4.27e-05, 1.15e-05, -7.79e-07, 1.08e-08),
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
