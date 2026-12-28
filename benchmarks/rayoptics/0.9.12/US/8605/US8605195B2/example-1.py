"""US8605195B2/example-1: miniature camera lens, 4 elements, 4.888 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 4.888 / 2.8
HALF_FIELD = 35.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.816, 0.689, (1.5447, 56.2)),  # 1
    (1124000.0, 0.026, None),
    (0.0, 0.101, None),  # 3: stop
    (-25.691, 0.588, (1.632, 23.4)),
    (4.111, 0.834, None),  # 5
    (-5.771, 1.165, (1.5447, 56.2)),
    (-1.531, 0.667, None),
    (-4.817, 0.5, (1.5447, 56.2)),
    (2.375, 0.484, None),
    (0.0, 0.145, (1.5163, 64.1)),  # 10
    (0.0, 0.523408, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.08379, 1.0287e-02, 4.0833e-03, 3.0554e-03, 3.6443e-03, 0.0, 0.0),
    2: (-50.001, 5.6254e-02, -1.8541e-02, 6.1624e-03, -2.909e-03, 0.0, 0.0),
    4: (49.999, 6.6688e-02, -4.4421e-02, -1.2524e-02, 2.9366e-02, -2.2744e-02, 0.0),
    5: (-2.9162, 6.7961e-02, 3.0382e-03, -3.7774e-02, 4.1627e-02, -1.3557e-02, 0.0),
    6: (-11.58, -2.1222e-02, -1.9621e-02, 1.8968e-02, -7.5413e-03, 1.2527e-03, 0.0),
    7: (-4.5778, -1.0428e-01, 5.0051e-02, -2.5796e-02, 8.5558e-03, -1.0269e-03, 0.0),
    8: (0.05263, -8.9642e-02, 2.6541e-02, -9.755e-04, -4.9329e-04, 7.2438e-05, -3.1112e-06),
    9: (-12.208, -5.1175e-02, 1.2227e-02, -2.0305e-03, 2.0147e-04, -9.8778e-06, 1.662e-07),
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
