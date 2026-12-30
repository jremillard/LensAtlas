"""Camera lens, 7 elements, 24.06 mm, f/1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    6: (-1.0867768, -0.00032687899, -5.1371436e-05, -0.0001818376, 3.7614388e-05, -6.1217814e-06, 3.648276e-07, 2.533998e-08, -2.9629239e-09, 1.6193746e-10, 6.6172998e-12, 8.3773899e-14, -1.5306494e-14, -2.9919374e-15, -2.8418306e-16, -2.3804089e-17, -1.7565516e-18, -8.8029849e-20, 5.4685132e-21),
    7: (-1.1761418, -5.5296581e-05, -6.8958799e-05, 2.8464969e-05, -3.0841506e-05, 6.4059405e-06, -4.5627477e-07, -7.4763163e-09, 3.7589133e-09, 4.4219682e-11, -1.3263706e-12, -7.8275905e-13, -3.0151401e-14, -1.583933e-15, -2.8333679e-16, -2.6700946e-17, -8.1626512e-19, -1.1914021e-20, 6.3534512e-21),
    10: (-1.7463096, 0.0017672768, -0.0013697066, 0.00023434066, -1.4696107e-05, -2.6726938e-06, 5.8166307e-07, -5.1714746e-08, 3.3108816e-09, -9.324855e-11, -5.382137e-12, -2.4410086e-13, 8.9853324e-15, 1.7469691e-15, 2.4056375e-16, 6.3911149e-18, 2.8280214e-18, -1.6309097e-19, -1.8068655e-20),
    11: (0.1897725, 0.0028600006, -0.0016922662, 0.00031371638, -3.9085035e-05, 3.1387872e-06, -2.5929509e-07, 2.8790162e-08, -2.3153645e-09, 6.4159536e-11, 1.406393e-12, 1.2240166e-13, 2.5193301e-15, -3.4131672e-15, -1.5643113e-17, 2.6651905e-17, -1.272615e-18, 3.4469932e-20, -1.0397494e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-22.46, 0.9, 1.64769),  # 1
    (102.28, 0.1, None),
    (12.57, 5.02, 1.883),
    (-21.08, 0.7, 1.84666),
    (-332.22, 2.06, None),  # 5
    (24.5, 1.0, 1.68893),
    (18.2, 2.74, None),
    (-26.91, 4.0, 1.72916),
    (-10.84, 1.95, None),
    (-65.91, 2.8, 1.49023),  # 10
    (-211.14, 1.48, None),
    (-14.65, 1.0, 1.57135),
    (284.34, 7.983953, None),  # 13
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
