"""US9638898B2/embodiment-1: miniature camera lens, 5 elements, 4.109 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.109 / 2.2
HALF_FIELD = 34.893

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17, None),  # 1: stop
    (2.1489, 0.645, (1.535, 56.16)),
    (-8.2149, 0.023, None),
    (4.2662, 0.302, (1.614, 25.577)),
    (1.6236, 0.4023, None),  # 5
    (4.5097, 0.4861, (1.535, 56.16)),
    (21.1852, 0.5365, None),
    (3.9426, 0.6314, (1.535, 56.16)),
    (1.9422, 0.2267, None),
    (0.9975, 0.5925, (1.535, 56.16)),  # 10
    (1.0772, 0.35, None),
    (0.0, 0.3, (1.517, 64.198)),
    (0.0, 0.6068, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.117e-02, -4.623e-03, -8.926e-03, -9.32e-03, 0.0, 0.0, 0.0),
    3: (0.0, 1.812e-02, -7.453e-02, 3.686e-02, -1.23e-02, 0.0, 0.0, 0.0),
    4: (0.0, -5.379e-02, 9.387e-03, -1.272e-02, 1.637e-02, 0.0, 0.0, 0.0),
    5: (0.0, -1.095e-01, 7.311e-02, -6.365e-02, 2.498e-02, 0.0, 0.0, 0.0),
    6: (0.0, -2.784e-02, 1.933e-02, -7.745e-03, -3.34e-03, 2.097e-03, 3.267e-03, -1.046e-03),
    7: (0.0, -3.851e-02, -2.759e-02, 2.542e-02, -2.442e-04, -6.72e-03, 1.522e-03, 1.236e-03),
    8: (0.0, 1.232e-02, -7.016e-02, 3.997e-02, -2.197e-02, 4.515e-03, 0.0, 0.0),
    9: (-36.49, 3.099e-02, -1.798e-02, 4.675e-04, -2.736e-04, 0.0, 0.0, 0.0),
    10: (-5.604, -9.334e-02, -4.533e-03, 1.187e-02, -6.781e-04, -6.982e-04, -1.354e-04, 5.108e-05),
    11: (-4.108, -8.296e-02, 1.695e-02, -2.682e-03, 3.04e-04, -1.981e-05, -5.846e-06, 9.419e-07),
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
