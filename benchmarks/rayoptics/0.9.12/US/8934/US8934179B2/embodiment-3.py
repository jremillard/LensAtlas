"""US8934179B2/embodiment-3: miniature camera lens, 5 elements, 4.142 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.142 / 2.2
HALF_FIELD = 34.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.872, 0.591, (1.535, 56.16)),
    (-5.548, 0.047, None),
    (6.355, 0.276, (1.635, 23.91)),
    (1.71, 0.458, None),  # 5
    (8.5, 0.392, (1.535, 56.16)),
    (9.6, 0.338, None),
    (7.528, 0.523, (1.535, 56.16)),
    (736.753, 0.248, None),
    (1.973, 0.848, (1.535, 56.16)),  # 10
    (1.509, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.217, 3.626e-02, -2.837e-02, 3.465e-02, -3.54e-02, 0.0, 0.0, 0.0),
    3: (0.0, 1.141e-01, -1.313e-01, 4.347e-02, -1.263e-02, 0.0, 0.0, 0.0),
    4: (0.0, 2.186e-02, 5.007e-02, -1.746e-01, 1.461e-01, -3.23e-02, 0.0, 0.0),
    5: (-0.9585, -9.693e-02, 2.423e-01, -3.158e-01, 2.226e-01, -5.368e-02, 0.0, 0.0),
    6: (0.0, -1.324e-01, 5.992e-02, 3.496e-03, -3.148e-02, 5.376e-02, -1.885e-02, 0.0),
    7: (-259.4, -1.128e-01, -1.993e-02, 7.347e-03, 2.043e-02, 0.0, 0.0, 0.0),
    8: (-36.8, 5.806e-02, -6.128e-02, -2.306e-02, 1.553e-02, 4.864e-03, -2.728e-03, 0.0),
    9: (0.0, -4.213e-02, 1.01e-01, -1.037e-01, 4.024e-02, -5.715e-03, 0.0, 0.0),
    10: (0.0, -2.636e-01, 8.066e-02, -1.206e-02, -3.81e-03, 9.779e-04, 0.0, 0.0),
    11: (-2.505, -1.306e-01, 4.791e-02, -1.38e-02, 2.514e-03, -2.677e-04, 8.035e-06, 7.957e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
