"""US9638898B2/embodiment-2: miniature camera lens, 5 elements, 4.132 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 4.132 / 2.05
HALF_FIELD = 34.665

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17, None),  # 1: stop
    (2.317, 0.703, (1.535, 56.16)),
    (-6.466, 0.023, None),
    (4.3996, 0.3216, (1.614, 25.577)),
    (1.6494, 0.3864, None),  # 5
    (5.032, 0.4858, (1.535, 56.16)),
    (20.301, 0.5099, None),
    (3.75, 0.6418, (1.535, 56.16)),
    (2.2043, 0.239, None),
    (1.0761, 0.6148, (1.535, 56.16)),  # 10
    (1.1228, 0.31, None),
    (0.0, 0.3, (1.517, 64.198)),
    (0.0, 0.6672, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.099e-02, -4.167e-03, -6.781e-03, -6.771e-03, 0.0, 0.0, 0.0),
    3: (0.0, 2.086e-02, -7.287e-02, 3.669e-02, -1.165e-02, 0.0, 0.0, 0.0),
    4: (0.0, -5.4e-02, 8.212e-03, -1.508e-02, 1.249e-02, 0.0, 0.0, 0.0),
    5: (0.0, -1.133e-01, 7.166e-02, -6.39e-02, 2.004e-02, 0.0, 0.0, 0.0),
    6: (0.0, -2.958e-02, 2.067e-02, -6.801e-03, -3.312e-03, 1.848e-03, 3.163e-03, -1.033e-03),
    7: (0.0, -4.349e-02, -2.855e-02, 2.643e-02, 3.512e-04, -6.477e-03, 1.632e-03, 1.211e-03),
    8: (0.0, 1.49e-02, -6.94e-02, 3.936e-02, -2.208e-02, 4.611e-03, 0.0, 0.0),
    9: (-45.11, 3.359e-02, -1.927e-02, 4.407e-04, -3.767e-04, 0.0, 0.0, 0.0),
    10: (-5.884, -9.054e-02, -6.254e-03, 1.213e-02, -6.063e-04, -7.167e-04, -1.384e-04, 5.204e-05),
    11: (-4.018, -8.187e-02, 1.706e-02, -2.759e-03, 3.289e-04, -1.526e-05, -5.627e-06, 7.311e-07),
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
