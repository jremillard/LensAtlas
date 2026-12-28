"""US8934179B2/embodiment-2: miniature camera lens, 5 elements, 4.159 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.159 / 2.2
HALF_FIELD = 34.499

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.225, None),  # 1: stop
    (1.874, 0.584, (1.535, 56.16)),
    (-21.965, 0.1, None),
    (33.438, 0.26, (1.635, 23.91)),
    (2.343, 0.238, None),  # 5
    (3.866, 0.61, (1.535, 56.16)),
    (11.067, 0.386, None),
    (4.133, 0.505, (1.535, 56.16)),
    (41.27, 0.46, None),
    (2.315, 0.723, (1.535, 56.16)),  # 10
    (1.261, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.486, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.886, 3.969e-02, -2.319e-02, 5.384e-02, -4.879e-02, 3.911e-03, 5.711e-03, -8.275e-04),
    3: (438.8, 1.085e-01, -1.011e-01, 2.255e-02, -1.427e-02, -2.987e-03, 4.239e-03, 6.893e-03),
    4: (0.03059, 3.059e-02, 3.157e-02, -1.821e-01, 1.166e-01, -1.491e-02, 1.644e-03, 2.378e-03),
    5: (-1.458, -1.085e-01, 2.07e-01, -3.22e-01, 2.36e-01, -5.626e-02, 2.691e-03, 7.048e-05),
    6: (0.0, -1.362e-01, 3.78e-02, 4.319e-03, -2.479e-02, 6.121e-02, -1.878e-02, -3.516e-03),
    7: (28.33, -1.136e-01, -2.293e-03, -1.024e-03, 2.075e-02, 3.672e-03, 0.0, -8.156e-04),
    8: (-25.37, 4.457e-02, -4.656e-02, -2.172e-02, 1.441e-02, 4.481e-03, -2.487e-03, 5.868e-05),
    9: (-76210.0, -2.654e-02, 8.015e-02, -9.668e-02, 4.17e-02, -6.034e-03, -1.193e-04, 1.723e-05),
    10: (-14.32, -1.977e-01, 7.206e-02, -1.899e-02, 2.427e-03, 0.0, 0.0, 0.0),
    11: (-4.589, -1.031e-01, 4.359e-02, -1.337e-02, 2.537e-03, -2.484e-04, 5.549e-06, 5.752e-07),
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
