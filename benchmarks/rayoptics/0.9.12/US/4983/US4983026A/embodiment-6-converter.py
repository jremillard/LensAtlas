"""Camera lens, 7 elements, 53.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -9.9057e-06, -3.7897e-07, 1.9095e-08, 5.3082e-13, -9.869e-17),
    10: (0.0, 0.0001523, 5.7175e-06, -3.5672e-08, -6.1445e-12, -5.8938e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.3, 5.0, 1.6968),  # 1
    (24.663, 1.52, None),
    (-47.034, 1.15, 1.6727),
    (10.029, 0.95, None),
    (17.534, 4.0, 1.757),  # 5
    (-17.534, 0.1, None),
    (-20.071, 1.3, 1.4914),
    (-91.526, 1.3, None),
    (0.0, 1.8, None),
    (84.559, 2.0, 1.584),  # 10
    (-15.197, 1.0, None),
    (-9.375, 2.49, 1.5927),
    (-7.349, 6.5, 1.9006),
    (-25.307, 26.033, None),  # 14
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
out["ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
