# Camera lens focused by turning a freeform element beside its axis, 4 elements, example 6

- lens: US4650292A/example-6
- source: US4650292A
- example: 6th example, FIG. 9, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, freeform XY polynomial
- materials: model glass
- configurations: 1
- object: finite
- f_number: 10
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Polaroid that is focused without moving along the axis. Two thin plastic plates have
freeform faces that lie close together and nearly cancel each other. When one plate turns about a
point beside the lens, the pair acts as a weak lens of changing power. This idea was made for
folding instant cameras, where there is no room to move a lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = sum of the coefficients times x^i y^j. The surface has no radius of its own;
  its power is in the terms x^2 and y^2.

## System

- Object at a distance of 16.76 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter 0.1.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1498 | 0.0426 | 1.4917 / 57.4 (acrylic) |  |
| 2 | 0.189 | 0.0856 | air | asphere |
| 3 | infinity | 0.012 | 1.4917 / 57.4 (acrylic) |  |
| 4 | infinity | 0.0122 | air | XY polynomial, turnable element, stop |
| 5 | infinity | 0.012 | 1.4917 / 57.4 (acrylic) | XY polynomial, fixed element |
| 6 | -42.553191 | 0.1073 | air | asphere |
| 7 | 17.415535 | 0.0122 | 1.5905 / 30.9 (polystyrene) | asphere |
| 8 | infinity | 0.6813 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.003E+01 | -6.781E+00 | 1.485E-03 | 1.624E-05 |
| 6 | 0 | -1.434E+00 | -3.274E-02 | -1.099E-04 | -2.97E-07 |
| 7 | 0 | 2.637E+00 | 1.084E+01 | 1.192E-01 | 1.233E-03 |

| term | surface 4 | surface 5 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | 4.66E-01 | 6.2957E-01 |
| x^1 y^1 | 7.7017E-02 | 7.8618E-02 |
| x^0 y^2 | 4.6026E-01 | 6.2204E-01 |
| x^3 y^0 | 1.1176E+00 | 1.1489E+00 |
| x^2 y^1 | -8.2694E-02 | -9.1447E-02 |
| x^1 y^2 | 2.4534E+00 | 2.5386E+00 |
| x^0 y^3 | 5.594E-02 | 5.3522E-02 |
| x^4 y^0 | 5.6821E-02 | -2.6405E+01 |
| x^3 y^1 | 2.175E+00 | 2.584E+00 |
| x^2 y^2 | -4.9442E+00 | -5.7886E+01 |
| x^1 y^3 | -6.9085E+00 | -8.1771E+00 |
| x^0 y^4 | -9.3669E-02 | -2.6554E+01 |
| x^5 y^0 | 5.4783E+00 | 2.4635E+00 |
| x^4 y^1 | 1.1101E+01 | 1.1114E+01 |
| x^3 y^2 | -1.8539E+02 | -2.1302E+02 |
| x^2 y^3 | -5.6624E+00 | -5.6598E+00 |
| x^1 y^4 | 2.5269E+02 | 2.4719E+02 |
| x^0 y^5 | -1.235E+01 | -1.2256E+01 |
| x^6 y^0 | 4.2151E-03 | 2.2366E-02 |
| x^5 y^1 | -1.8961E-01 | -1.8964E-01 |
| x^4 y^2 | -1.0823E-02 | 4.3619E-02 |
| x^3 y^3 | 1.3247E-01 | 1.3249E-01 |
| x^2 y^4 | 1.8329E-03 | 5.6275E-02 |
| x^1 y^5 | 4.869E-02 | 4.8709E-02 |
| x^0 y^6 | 3.6013E-04 | 1.851E-02 |
| x^8 y^0 |  | 5.7177E-05 |
| x^6 y^2 |  | 2.2871E-04 |
| x^4 y^4 |  | 3.4306E-04 |
| x^2 y^6 |  | 2.2871E-04 |
| x^0 y^8 |  | 5.7177E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| scale_focal_length | magnification times object distance, absolute value |  | 0.9843 |  | 0.035 | printed | constructional data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a scale focal length of 1. The camera lens has 125 mm. The object distance
  (16.76) is the middle one the lens was made for.
- "Scale focal length" is the word of the patent for the magnification times the object distance.
  The patent says that it may include the distortion of the middle part of the picture; near the
  axis it comes out 1 to 3 percent smaller here.
- The stop is not in the table. The first polynomial face is taken as the stop. No expected value
  depends on it.
- The patent prints no index. The usual d-line values of acrylic, polystyrene are used.
- Check: rays with an opening of f/12 and fields up to 20 degrees meet within 0.0006 (rms) at the
  printed image distance, with all polynomial terms.
- To focus at infinity the turnable element turns about a point beside the axis, 1.0 inch away for
  the lens of 125 mm. In the scale used here this point lies at y = -0.2032. A turn of about 7.7
  degrees focuses to infinity (calculated); the axis point is then as sharp as here.
- The radii of surfaces 6 and 7 are printed as -0.0235 and 0.05742. These numbers are curvatures:
  with them the image distance follows to 0.0005. The radii here are 1 divided by them.
- The term x^4 y^0 of surface 5 is printed as +26.405. The other examples and the terms x^2 y^2 and
  y^4 have a minus sign; with it the picture on the axis is six times sharper, so it is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
