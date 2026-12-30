"""Infrared scanning camera optics of an aircraft turret, behind the scan mirror, f = 50 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -8.34939e-07, 1.88135e-09, -4.11252e-12, 3.33013e-15),
    3: (0.0, -1.63317e-06, -2.69587e-09, 1.1111e-11, -3.21994e-14),
    5: (0.0, -4.5752e-06, 2.38032e-09, -6.5616e-12, 5.07377e-15),
    7: (0.0, 2.13285e-05, 4.71215e-09, 8.89595e-11, -5.00957e-13),
    10: (0.0, 1.19285e-05, -1.12596e-08, 1.91841e-10, -1.16197e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.1751, 8.1077, 3.2778),  # 1
    (183.4726, 7.6886, None),
    (41.5221, 11.7856, 3.2778),
    (26.5557, 59.7535, None),
    (-56.913, 13.0404, 3.2778),  # 5
    (-37.9959, 45.4762, None),
    (51.3128, 2.3597, 2.2002),
    (19.1694, 1.9533, None),
    (23.683, 3.3579, 3.2778),
    (74.7067, 4.9454, None),  # 10
    (0.0, 1.016, 4.0031),
    (0.0, 0.0, None),
    (0.0, 12.4841, None),
    (0.0, 0.508, 4.0031),
    (0.0, 9.8552, None),  # 15
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
