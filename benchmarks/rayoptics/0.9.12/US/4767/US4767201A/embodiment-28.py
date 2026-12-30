"""Camera lens, 5 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    8: (-0.106071, 0.000495645, 0.0, 2.94707e-06, 1.98839e-08, -3.83365e-10, -2.6912e-12, -1.06186e-14, 8.33083e-17, 2.91031e-18),
    9: (-0.416566, 0.000679564, 0.0, 6.75223e-09, -4.41548e-08, -6.63263e-10, -9.01936e-12, -1.01266e-13, 0.0, -9.57618e-18),
    10: (-0.58371, 0.00276906, 0.0, 1.12684e-06, 0.0, -5.81019e-10, 0.0, -8.5802e-13, 0.0, -3.54324e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.645, 8.33, 1.62041),  # 1
    (46.865, 3.23, None),
    (-53.761, 1.67, 1.84666),
    (45.425, 0.81, None),
    (50.615, 6.17, 1.72825),  # 5
    (-49.001, 0.33, None),
    (-1752.554, 2.67, 1.492),
    (-81.43, 21.79, None),
    (-14.538, 2.67, 1.492),
    (-19.752, 47.79, None),  # 10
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
